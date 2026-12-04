"""Structure tests of the LLD probe prompts, the rule that runs them and their review-log rows.

Each test checks the headings, field names, verdict words, paths and other literal values a spec
depends on, not its wording. A spec that names none is verified by review, and is cited in the
comment block below so the coherence check finds it (see the specs file's preamble).
"""

from __future__ import annotations

import re
from typing import TYPE_CHECKING

import pytest

from tests.support import REPO_ROOT

if TYPE_CHECKING:
    from pathlib import Path

PROBES = REPO_ROOT / "tools" / "lld-probes"
EDGE_PROMPT = PROBES / "edge-case-probe.md"
COVERAGE_PROMPT = PROBES / "decision-coverage.md"
AGENTS_MD = REPO_ROOT / "AGENTS.md"
LOG_README = REPO_ROOT / "docs" / "review-log" / "README.md"
SPECS = REPO_ROOT / "docs" / "intent" / "lld-probes" / "lld-probes-specs.md"
THIS_FILE = REPO_ROOT / "tests" / "test_lld_probes.py"

# Specs that name no literal value a structure test could check. They are verified by review.
# @spec PROBE-EDGE-002, PROBE-EDGE-003, PROBE-EDGE-004, PROBE-EDGE-006, PROBE-EDGE-007
# @spec PROBE-EDGE-008, PROBE-EDGE-009, PROBE-EDGE-010, PROBE-EDGE-011, PROBE-EDGE-012
# @spec PROBE-EDGE-013, PROBE-EDGE-018, PROBE-EDGE-019, PROBE-EDGE-020, PROBE-EDGE-021
# @spec PROBE-EDGE-022, PROBE-EDGE-023, PROBE-EDGE-024, PROBE-EDGE-025
# @spec PROBE-COV-001, PROBE-COV-002, PROBE-COV-003, PROBE-COV-004, PROBE-COV-005
# @spec PROBE-COV-007, PROBE-COV-008, PROBE-COV-011, PROBE-COV-013, PROBE-COV-014
# @spec PROBE-COV-016
# @spec PROBE-RUN-002, PROBE-RUN-003, PROBE-RUN-005, PROBE-RUN-006, PROBE-RUN-007
# @spec PROBE-RUN-009, PROBE-RUN-010, PROBE-RUN-013, PROBE-RUN-014, PROBE-RUN-016
# @spec PROBE-RUN-017, PROBE-RUN-018, PROBE-RUN-019, PROBE-RUN-020, PROBE-RUN-021

# Wording that would give a reader a quota or a cap (PROBE-FILE-002).
QUOTA = re.compile(
    r"\b(at least|at most|no more than|no fewer than|up to|maximum of|minimum of)\s+"
    r"(\d+|one|two|three|four|five|ten)\s+(findings?|gaps?|paths?|words?|lines?|rows?)\b",
    flags=re.IGNORECASE,
)

# Wording that would give a reader a persona or a stance (PROBE-FILE-003).
PERSONA = re.compile(
    r"\b(cynical|adversarial|skeptical|sceptical|hostile|ruthless|persona)\b"
    r"|\byou are an? [\w-]+ (reviewer|critic|auditor|hunter|tracer|engineer|expert)\b",
    flags=re.IGNORECASE,
)


def code_spans(text: str) -> set[str]:
    """The contents of every inline code span in a Markdown text."""
    return set(re.findall(r"`([^`\n]+)`", text))


def report_template(text: str) -> str:
    """The first fenced `markdown` block of a prompt, which holds its report's layout."""
    match = re.search(r"^```markdown\n(.*?)^```", text, flags=re.DOTALL | re.MULTILINE)
    assert match, "the prompt has no fenced markdown block for its report"
    return str(match.group(1))


def template_headings(text: str) -> list[str]:
    """The headings of a prompt's report layout, in order."""
    found = re.finditer(r"^#+ (.+)$", report_template(text), flags=re.MULTILINE)
    return [str(heading.group(1)) for heading in found]


def probes_rule() -> str:
    """The `LLD probes` working rule in AGENTS.md, with any bullets nested under it."""
    lines = AGENTS_MD.read_text().splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith("- **LLD probes:**")]
    assert len(starts) == 1, "AGENTS.md has no single `LLD probes` working rule"
    rule = [lines[starts[0]]]
    for line in lines[starts[0] + 1 :]:
        if line.startswith(("- ", "#")):
            break
        rule.append(line)
    return "\n".join(rule)


def probe_row_rule() -> str:
    """The review-log README's bullet on rows with phase *Probe*."""
    bullets = [
        line
        for line in LOG_README.read_text().splitlines()
        if line.startswith("- ") and "phase *Probe*" in line
    ]
    assert len(bullets) == 1, "the review-log README has no single bullet on *Probe* rows"
    return bullets[0]


# @spec PROBE-FILE-001
@pytest.mark.parametrize("prompt", [EDGE_PROMPT, COVERAGE_PROMPT], ids=lambda path: path.name)
def test_prompt_files_exist_outside_the_skills_package(prompt: Path) -> None:
    """Both prompts are files under `tools/lld-probes/`, not in the skills package."""
    assert prompt.is_file()
    assert (REPO_ROOT / "skills") not in prompt.parents


# @spec PROBE-FILE-002
@pytest.mark.parametrize("prompt", [EDGE_PROMPT, COVERAGE_PROMPT], ids=lambda path: path.name)
def test_prompts_set_no_quota_or_cap(prompt: Path) -> None:
    """Neither prompt gives a number of findings to reach or a limit on the report."""
    assert not QUOTA.search(prompt.read_text())


# @spec PROBE-FILE-003
def test_edge_case_prompt_gives_no_persona() -> None:
    """The edge-case prompt names no persona or reviewing stance."""
    assert not PERSONA.search(EDGE_PROMPT.read_text())


# @spec PROBE-EDGE-001
def test_edge_case_steps_are_in_order() -> None:
    """The edge-case prompt's four numbered steps have the specified headings, in order."""
    steps = re.findall(r"^## Step (\d+): (.+)$", EDGE_PROMPT.read_text(), flags=re.MULTILINE)
    assert steps == [("1", "Trace"), ("2", "Fixed sets"), ("3", "Second pass"), ("4", "Claims")]


# @spec PROBE-EDGE-005
@pytest.mark.parametrize("barred", ["*-specs.md", "tests/", "backlog/", "tmp/"])
def test_edge_case_prompt_names_the_files_it_bars(barred: str) -> None:
    """The edge-case prompt names each kind of file the reader doesn't open."""
    assert barred in code_spans(EDGE_PROMPT.read_text())


# @spec PROBE-EDGE-014
def test_edge_case_report_has_four_parts_in_order() -> None:
    """The edge-case report's layout has the four specified parts, in order."""
    assert template_headings(EDGE_PROMPT.read_text()) == [
        "Findings",
        "Coverage",
        "Outside the LLD",
        "Questions",
    ]


# @spec PROBE-EDGE-015, PROBE-EDGE-016
@pytest.mark.parametrize(
    "token",
    [
        "Where",
        "Kind",
        "When",
        "Gap",
        "Consequence",
        "Confidence",
        "path",
        "claim",
        "high",
        "medium",
        "low",
    ],
)
def test_edge_case_prompt_names_each_field_and_value(token: str) -> None:
    """The edge-case prompt names each finding field and each value a field can take."""
    assert token in code_spans(EDGE_PROMPT.read_text())


# @spec PROBE-EDGE-017, PROBE-COV-010, PROBE-COV-012
@pytest.mark.parametrize("prompt", [EDGE_PROMPT, COVERAGE_PROMPT], ids=lambda path: path.name)
def test_prompts_name_the_empty_part_marker(prompt: Path) -> None:
    """Each prompt names `None` as what an empty part of its report says."""
    assert "None" in code_spans(prompt.read_text())


# @spec PROBE-EDGE-026, PROBE-COV-017
@pytest.mark.parametrize("prompt", [EDGE_PROMPT, COVERAGE_PROMPT], ids=lambda path: path.name)
def test_prompts_name_the_tool_that_writes_the_report(prompt: Path) -> None:
    """Each prompt names the `Write` tool as how the reader saves its report."""
    assert "Write" in code_spans(prompt.read_text())


# @spec PROBE-COV-006
@pytest.mark.parametrize("verdict", ["covered", "uncovered", "contradicted", "no behaviour"])
def test_coverage_prompt_names_each_verdict(verdict: str) -> None:
    """The coverage prompt names each of the four verdicts."""
    assert verdict in code_spans(COVERAGE_PROMPT.read_text())


# @spec PROBE-COV-009
def test_coverage_report_has_two_parts_in_order() -> None:
    """The coverage report's layout has the two specified parts, in order."""
    assert template_headings(COVERAGE_PROMPT.read_text()) == ["Findings", "All rows"]


# @spec PROBE-COV-015
@pytest.mark.parametrize("marker", ["[D]", "[ ]", "[x]"])
def test_coverage_prompt_names_each_spec_marker(marker: str) -> None:
    """The coverage prompt names each spec marker it treats differently."""
    assert marker in code_spans(COVERAGE_PROMPT.read_text())


# @spec PROBE-RUN-001
@pytest.mark.parametrize("prompt", [EDGE_PROMPT, COVERAGE_PROMPT], ids=lambda path: path.name)
def test_rule_names_each_prompt_by_its_path(prompt: Path) -> None:
    """The probes rule names each prompt by its repo-relative path."""
    assert prompt.relative_to(REPO_ROOT).as_posix() in code_spans(probes_rule())


# @spec PROBE-RUN-001
def test_rule_names_only_paths_that_exist() -> None:
    """Every `tools/` path the probes rule names is a file in this repo."""
    named = [span for span in code_spans(probes_rule()) if span.startswith("tools/")]
    assert named
    assert not [path for path in named if not (REPO_ROOT / path).is_file()]


# @spec PROBE-RUN-004
def test_rule_names_the_subagent_type() -> None:
    """The probes rule says a run is a general-purpose subagent."""
    assert "general-purpose" in probes_rule()


# @spec PROBE-RUN-008
@pytest.mark.parametrize(
    "path",
    ["tmp/review-waves/<component>/probes/", "edge-case-<n>.md", "decision-coverage-<n>.md"],
)
def test_rule_names_where_reports_are_saved(path: str) -> None:
    """The probes rule names the folder and file names of the saved reports."""
    assert path in code_spans(probes_rule())


# @spec PROBE-RUN-015
@pytest.mark.parametrize("path", ["edge-case-<n>b.md", "decision-coverage-<n>b.md"])
def test_rule_names_a_second_dispatchs_report_file(path: str) -> None:
    """The probes rule names the report file a run's second dispatch writes."""
    assert path in code_spans(probes_rule())


# @spec PROBE-RUN-011
def test_rule_names_the_probe_phase() -> None:
    """The probes rule names the review-log phase a run's row has."""
    assert "*Probe*" in probes_rule()


# @spec PROBE-RUN-012
@pytest.mark.parametrize(
    "cell",
    ["*Wave*", "*Lenses*", "*Found*", "*Accepted*", "*Deferred*", "*Rejected*", "*Fix-caused*"],
)
def test_log_readme_says_what_each_probe_cell_holds(cell: str) -> None:
    """The review-log README's *Probe* bullet names each cell it defines."""
    assert cell in probe_row_rule()


# @spec PROBE-RUN-012
def test_log_readme_gives_the_fix_caused_placeholder() -> None:
    """The review-log README's *Probe* bullet gives the dash a *Fix-caused* cell holds."""
    assert "`\N{EN DASH}`" in probe_row_rule()


def test_every_spec_is_cited_here() -> None:
    """Every spec in the specs file is cited in this file, by a test or in the review block."""
    specs = set(re.findall(r"\*\*(PROBE-[A-Z]+-\d{3})\*\*", SPECS.read_text()))
    cited: set[str] = set()
    for line in re.findall(r"^# @spec (.+)$", THIS_FILE.read_text(), flags=re.MULTILINE):
        cited.update(spec.strip() for spec in line.split(","))
    assert specs
    assert specs == cited
