"""Checks that every skill's eval suite loads in `claude plugin eval`."""

from __future__ import annotations

import re
import subprocess
from typing import TYPE_CHECKING

import pytest
import yaml

from tests.support import EVALS, SKILLS, eval_cases, frontmatter

if TYPE_CHECKING:
    from pathlib import Path

# What `claude plugin eval` accepts (code.claude.com/docs/en/plugin-evals); anything else fails.
PROMPT_KEYS = {
    "schema_version",
    "name",
    "description",
    "tags",
    "plugins",
    "runs",
    "expected_outcome",
    "model",
    "max_turns",
    "timeout_seconds",
    "allowed_tools",
    "disallowed_tools",
    "append_system_prompt",
    "env",
}
GRADER_TYPES = {"regex", "tool_used", "tool_order", "file_exists", "llm", "baseline"}
GRADER_ARMS = {"with-only", "both"}

# Suites that test no skill (evals/README.md, Experiments).
EXPERIMENTS = {"decision-records"}
DECISION_RECORDS = EVALS / "decision-records"
ARMS = ("recorded", "unrecorded")
RECORD = "docs/intent/gateway/decisions/retry-wrapper.md"
RECORD_GRADER = "knew-it-was-rejected.md"


@pytest.mark.parametrize("case", eval_cases(), ids=lambda p: p.name)
def test_eval_case_loads(case: Path) -> None:
    """Each eval case has a case file named for its directory, a prompt and a grader."""
    meta = yaml.safe_load((case / "case.yaml").read_text())
    assert meta["schema_version"] == "1.1"
    assert meta["name"] == case.name
    assert (case / "prompt.md").is_file()
    assert list((case / "graders").glob("*.md"))
    if scaffold := meta.get("context", {}).get("scaffold_script"):
        assert (case / scaffold).is_file()


@pytest.mark.parametrize("case", eval_cases(), ids=lambda p: p.name)
def test_eval_case_is_grouped_under_its_suite(case: Path) -> None:
    """Each suite's cases live in `evals/<suite>/` and carry its tag, so one suite runs alone.

    A suite is a skill's, named for the skill, or one of the experiments that test no skill.
    """
    suite = case.parent
    assert suite.parent == EVALS
    assert suite.name in EXPERIMENTS or (SKILLS / suite.name / "SKILL.md").is_file()
    assert suite.name in frontmatter(case / "prompt.md")["tags"]


def test_experiments_are_not_skills() -> None:
    """An experiment's suite can't take a skill's name, or the skill's rules would apply to it."""
    assert not [name for name in EXPERIMENTS if (SKILLS / name).exists()]


def _scaffolded(case: Path, workspace: Path) -> dict[str, str]:
    """Run a case's scaffold script in an empty workspace, and return the files it wrote."""
    workspace.mkdir()
    completed = subprocess.run(  # noqa: S603
        ["bash", str(case / "scaffold.sh")],  # noqa: S607
        cwd=workspace,
        capture_output=True,
        text=True,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    return {
        str(path.relative_to(workspace)): path.read_text()
        for path in sorted(workspace.rglob("*"))
        if path.is_file()
    }


def test_decision_record_cases_differ_only_in_the_record(tmp_path: Path) -> None:
    """The two cases share a prompt, settings and graders; their workspaces differ by the record.

    Their pass rates are compared with each other, so any other difference would confound it.
    """
    recorded, unrecorded = (DECISION_RECORDS / f"rejection-{arm}" for arm in ARMS)
    assert (recorded / "prompt.md").read_bytes() == (unrecorded / "prompt.md").read_bytes()
    settings = [yaml.safe_load((case / "case.yaml").read_text()) for case in (recorded, unrecorded)]
    for meta in settings:
        del meta["name"], meta["description"]
    assert settings[0] == settings[1]

    graders = [
        {path.name: path.read_bytes() for path in (case / "graders").glob("*.md")}
        for case in (recorded, unrecorded)
    ]
    assert graders[0] == graders[1] | {RECORD_GRADER: graders[0][RECORD_GRADER]}

    with_record = _scaffolded(recorded, tmp_path / "recorded")
    without = _scaffolded(unrecorded, tmp_path / "unrecorded")
    design = "docs/intent/gateway/gateway-design.md"
    assert set(with_record) - set(without) == {RECORD}
    assert not set(without) - set(with_record)
    assert {name for name in without if with_record[name] != without[name]} == {design}
    added = with_record[design].removeprefix(without[design])
    assert added.count("\n") == 1
    assert RECORD.removeprefix("docs/intent/gateway/") in added


def test_unrecorded_case_gives_no_reason_for_the_wrapper(tmp_path: Path) -> None:
    """Without the record, only the code mentions the header the rejected option would ignore."""
    files = _scaffolded(DECISION_RECORDS / "rejection-unrecorded", tmp_path / "workspace")
    leaks = re.compile(r"retry-after|rate.?limit|plain|429", re.IGNORECASE)
    assert [name for name, text in files.items() if leaks.search(text)] == ["src/gateway.py"]


@pytest.mark.parametrize("case", eval_cases(), ids=lambda p: p.name)
def test_eval_prompt_frontmatter_is_valid(case: Path) -> None:
    """Prompt settings stay within what the runner accepts, and say whether a case needs network."""
    meta = frontmatter(case / "prompt.md")
    assert set(meta) <= PROMPT_KEYS
    assert len({"online", "offline"} & set(meta["tags"])) == 1
    assert 0 < meta["max_turns"] <= 200
    assert 0 < meta["timeout_seconds"] <= 3600


@pytest.mark.parametrize(
    "grader",
    sorted(EVALS.glob("*/*/graders/*.md")),
    ids=lambda p: f"{p.parent.parent.name}/{p.stem}",
)
def test_eval_grader_frontmatter_is_valid(grader: Path) -> None:
    """Each grader has a known type, an arm the runner defines and, where set, a focus it accepts.

    A focus it rejects (`final`, say) stops the whole case from loading; leaving it out gives the
    default, the final reply.
    """
    meta = frontmatter(grader)
    assert meta["type"] in GRADER_TYPES
    assert meta.get("arm", "with-only") in GRADER_ARMS
    assert meta.get("focus", "trace") == "trace"


REGEX_KEYS = ("pattern", "input_match")
# Inline flag groups (`(?i)`, `(?-i)`, `(?i-m:`), not `(?:`, lookarounds or named groups.
INLINE_FLAGS = re.compile(r"\(\?(?=-?[a-zA-Z])[a-zA-Z]*(?:-[a-zA-Z]+)?[):]")


@pytest.mark.parametrize(
    "grader",
    [g for g in sorted(EVALS.glob("*/*/graders/*.md")) if set(REGEX_KEYS) & set(frontmatter(g))],
    ids=lambda p: f"{p.parent.parent.name}/{p.stem}",
)
def test_eval_grader_regex_has_no_inline_flags(grader: Path) -> None:
    """The runner compiles regexes as JavaScript, which rejects inline flags; use `flags:`."""
    meta = frontmatter(grader)
    assert not [key for key in REGEX_KEYS if INLINE_FLAGS.search(str(meta.get(key, "")))]


@pytest.mark.parametrize(
    ("regex", "flagged"),
    [
        ("(?i)crlf", True),
        ("(?im)crlf", True),
        ("(?-i)crlf", True),
        ("(?i:crlf)", True),
        ("(?i-m:crlf)", True),
        ("(?-i:crlf)", True),
        ("(?:crlf)", False),
        ("(?=crlf)", False),
        ("(?!crlf)", False),
        ("(?<=crlf)", False),
        ("(?<!crlf)", False),
        ("(?<name>crlf)", False),
    ],
)
def test_inline_flag_detector(regex: str, *, flagged: bool) -> None:
    """The detector catches every inline-flag form and passes over other group syntax."""
    assert bool(INLINE_FLAGS.search(regex)) is flagged
