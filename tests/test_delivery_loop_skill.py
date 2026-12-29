"""Structure tests of the delivery-loop skill and of this repo's move onto it.

A spec that says a file "shall state" something is checked here by the key terms the file must
name; review checks that the words say it one way.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
from pathlib import Path

import pytest

from tests.support import EVALS, REPO_ROOT, SKILLS, cited_by_evals, eval_cases, frontmatter

SKILL = SKILLS / "delivery-loop"
SKILL_MD = SKILL / "SKILL.md"
RULES = SKILL / "rules"
REFERENCES = SKILL / "references"
STEPS_MD = RULES / "steps.md"
AGENTS_MD = REPO_ROOT / "AGENTS.md"
REVIEW_LOG_README = REPO_ROOT / "docs" / "review-log" / "README.md"

CORE_FILES = ["backlog.md", "cadence.md", "commits.md", "review-loops.md", "steps.md"]

# Each step's reference, and a word that names the step in both `steps.md` and `SKILL.md`.
STEP_REFERENCES = {
    "slice.md": "slice",
    "stops.md": "stop",
    "review-loop.md": "wave",
    "briefs.md": "brief",
    "review-log.md": "review log",
    "hand-back.md": "hand",
}

TRIGGER = re.compile(
    r"^- Before (?P<step>.+), read the `delivery-loop` skill's "
    r"`references/(?P<file>[a-z-]+\.md)`\.$"
)
LINK = re.compile(r"\]\(([^)#]+)(?:#[^)]*)?\)")
# An annotation followed by an ID; the pattern is split so lidc doesn't read it as one.
ANNOTATION = re.compile("@" + r"spec\s+[A-Z][A-Z0-9]*-")

# Text that names this repo's particulars (DLV-LOOP-PKG-006).
REPO_PARTICULARS = [
    r"\bAD-\d+",
    r"docs/decisions/",
    r"docs/intent/",
    r"(?<![\w.])tools/",
    r"backlog/outbox/",
    r"backlog/private/",
    r"focus\.yml",
    r"mise run tasks",
    r"agentic_development",
]

# The working rules that move out of AGENTS.md whole (DLV-LOOP-REPO-003).
MOVED_RULE_LABELS = [
    "Commits",
    "Running the checks",
    "Checkpoints",
    "Spec-review findings",
    "Review waves",
    "Spec markers",
    "Skill limits in briefs",
    "README",
    "Which segment owns a file",
    "Subagents",
]

CADENCES = [r"every[ -]phase", r"three[ -]checkpoints?", r"delivery[ -]only", r"\bnone\b"]


def skill_text() -> list[Path]:
    """Return the files of skill text: `SKILL.md` and every file in `rules/` and `references/`."""
    return [SKILL_MD, *sorted(RULES.glob("*")), *sorted(REFERENCES.glob("*"))]


def read(path: Path) -> str:
    """Return a file's text with runs of whitespace, line breaks included, made single spaces."""
    return re.sub(r"\s+", " ", path.read_text())


def missing_terms(path: Path, terms: list[str]) -> list[str]:
    """Return the terms, as case-insensitive regexes, that a file doesn't contain."""
    text = read(path)
    return [term for term in terms if not re.search(term, text, flags=re.IGNORECASE)]


def triggers() -> dict[str, str]:
    """Return each reference `steps.md` names, mapped to the step its line names."""
    found: dict[str, str] = {}
    for line in STEPS_MD.read_text().splitlines():
        if match := TRIGGER.match(line):
            assert match["file"] not in found, f"steps.md names {match['file']} twice"
            found[match["file"]] = match["step"]
    return found


# --- Package ---------------------------------------------------------------------------------


# @spec DLV-LOOP-PKG-001
def test_skill_frontmatter_uses_only_agent_skills_fields() -> None:
    """Frontmatter limited to the spec's fields keeps the skill portable."""
    meta = frontmatter(SKILL_MD)
    assert sorted(meta) == ["description", "license", "name"]
    assert meta["name"] == "delivery-loop" == SKILL.name
    assert 0 < len(meta["description"].strip()) <= 1024
    assert meta["license"] == "Apache-2.0"


# @spec DLV-LOOP-PKG-002
def test_skill_md_is_under_500_lines() -> None:
    """The Agent Skills spec asks for a short main file, with detail in references."""
    assert len(SKILL_MD.read_text().splitlines()) < 500


# @spec DLV-LOOP-PKG-003
@pytest.mark.parametrize("path", [SKILL_MD, *sorted(REFERENCES.glob("*.md"))], ids=lambda p: p.name)
def test_relative_links_resolve_inside_the_skill(path: Path) -> None:
    """Every file the skill links to is there to read, inside the skill."""
    links = [link for link in LINK.findall(path.read_text()) if not re.match(r"[a-z]+:", link)]
    inside = SKILL.resolve()
    bad = [
        link
        for link in links
        if not (path.parent / link).is_file()
        or not (path.parent / link).resolve().is_relative_to(inside)
    ]
    assert not bad, bad


# @spec DLV-LOOP-PKG-003
@pytest.mark.parametrize("name", CORE_FILES)
def test_rule_files_hold_no_relative_links(name: str) -> None:
    """Rule files are read through a link from `.claude/rules/`, where a relative link breaks."""
    links = [
        link for link in LINK.findall((RULES / name).read_text()) if not re.match(r"[a-z]+:", link)
    ]
    assert not links, links


# @spec DLV-LOOP-PKG-004
def test_skill_carries_the_license() -> None:
    """A copy of the skill in another repo keeps its license."""
    assert (SKILL / "LICENSE.txt").read_text() == (REPO_ROOT / "LICENSE").read_text()


# @spec DLV-LOOP-PKG-005
def test_skill_text_has_no_spec_annotations() -> None:
    """Annotations in skill text would load into the agent's context on every run."""
    annotated = [p.name for p in skill_text() if ANNOTATION.search(p.read_text())]
    assert not annotated, annotated


# @spec DLV-LOOP-PKG-007
def test_core_stays_under_8000_characters() -> None:
    """The core loads in every session, so it stays about a page long."""
    assert sum(len((RULES / name).read_text()) for name in CORE_FILES) < 8000


# @spec DLV-LOOP-PKG-006
@pytest.mark.parametrize("pattern", REPO_PARTICULARS)
def test_skill_text_names_none_of_this_repos_particulars(pattern: str) -> None:
    """The shipped text stands in any repo with LID."""
    hits = [p.name for p in skill_text() if re.search(pattern, p.read_text())]
    assert not hits, hits


# --- Core and triggers -----------------------------------------------------------------------


# @spec DLV-LOOP-CORE-001
def test_core_holds_exactly_its_rule_files() -> None:
    """A repo overrides a rule by excluding its file, so the file names are an interface."""
    assert sorted(p.name for p in RULES.iterdir()) == CORE_FILES


# @spec DLV-LOOP-TRIG-001, DLV-LOOP-TRIG-002
def test_steps_names_each_reference_once() -> None:
    """Every step reference has one trigger, and every trigger names a reference that exists."""
    assert sorted(triggers()) == sorted(STEP_REFERENCES)
    assert sorted(p.name for p in REFERENCES.glob("*.md")) == sorted(STEP_REFERENCES)


# @spec DLV-LOOP-TRIG-001
@pytest.mark.parametrize(("name", "word"), sorted(STEP_REFERENCES.items()))
def test_trigger_names_its_step(name: str, word: str) -> None:
    """Each trigger names the step it guards in words of its own."""
    assert word in triggers()[name].lower()


# @spec DLV-LOOP-TRIG-003
@pytest.mark.parametrize(("name", "word"), sorted(STEP_REFERENCES.items()))
def test_skill_md_routes_the_step_to_the_same_reference(name: str, word: str) -> None:
    """`SKILL.md`'s routing table and `steps.md` send each step to one reference."""
    rows = [
        line
        for line in SKILL_MD.read_text().splitlines()
        if line.startswith("|") and f"references/{name}" in line
    ]
    assert len(rows) == 1, rows
    step = rows[0].split("|")[1].lower()
    assert word in step, rows[0]


# --- What each file states -------------------------------------------------------------------

# For each spec, the file that meets it and the key terms it must name.
STATED: dict[str, tuple[Path, list[str]]] = {
    "DLV-LOOP-CORE-002": (
        RULES / "commits.md",
        [
            r"agents don't commit",
            r"`commit-message\.md` at the repo root",
            r"summary line",
            r"blank line",
            r"git commit -F commit-message\.md",
            r"once",
            r"checks",
            r"review loops",
        ],
    ),
    "DLV-LOOP-CORE-003": (
        RULES / "commits.md",
        [r"re-read", r"just before", r"uncommitted draft", r"leave it", r"final stop"],
    ),
    "DLV-LOOP-CORE-007": (
        RULES / "commits.md",
        [r"developer makes every commit", r"lets agents commit", r"exclude", r"its own rule"],
    ),
    "DLV-LOOP-CORE-004": (
        RULES / "review-loops.md",
        [
            r"every slice, spec change and prior-art note",
            r"review loop before its commit",
            r"rules stop at the loop's escalation",
            r"asks for the commit anyway",
        ],
    ),
    "DLV-LOOP-CORE-005": (
        RULES / "backlog.md",
        [
            r"keeps a backlog",
            r"task tracker",
            r"an issue, a closing section, a spec marker or a report",
            r"open or deferred spec has a task citing its ID",
            r"logged default",
            r"decision task only if it is still open when the session ends",
        ],
    ),
    "DLV-LOOP-CORE-006": (RULES / "backlog.md", [r"without a backlog", r"final stop"]),
    "DLV-LOOP-CAD-001": (
        RULES / "cadence.md",
        [*CADENCES, r"default", r"experiment", r"greenfield", r"keeps a review log"],
    ),
    "DLV-LOOP-CAD-002": (
        RULES / "cadence.md",
        [
            r"instruction file",
            r"at launch",
            r"user-level",
            r"repo's choice wins",
            r"express authorization",
            r"inspectors",
            r"spec forks, ambiguous readings and cascades",
            r"no file names a cadence",
            r"can't tell",
            r"first stop",
        ],
    ),
    "DLV-LOOP-CAD-005": (
        RULES / "cadence.md",
        [r"at intake", r"under the slice's heading", r"picking the slice back up", r"next slice"],
    ),
    "DLV-LOOP-CAD-006": (RULES / "cadence.md", [r"at any time", r"rest of the slice"]),
    "DLV-LOOP-CAD-007": (
        RULES / "cadence.md",
        [r"HLD check", r"edge audit", r"tests stop", r"completion sign-off"],
    ),
    "DLV-LOOP-CAD-032": (
        RULES / "cadence.md",
        [r"before any tests", r"no tests or code", r"whole change"],
    ),
    "DLV-LOOP-CAD-008": (
        RULES / "cadence.md",
        [r"cascade into another segment", r"once triage has ruled", r"defensible default"],
    ),
    "DLV-LOOP-CAD-009": (RULES / "cadence.md", [r"triage's ruling stands"]),
    "DLV-LOOP-CAD-011": (
        RULES / "cadence.md",
        [r"intake", r"before drafting anything", r"one round", r"opening questions", r"intent"],
    ),
    "DLV-LOOP-CAD-013": (RULES / "cadence.md", [r"one stop, at delivery", r"decision log"]),
    "DLV-LOOP-CAD-014": (
        RULES / "cadence.md",
        [r"no stops", r"uncommitted changes", r"last message"],
    ),
    "DLV-LOOP-CAD-012": (
        RULES / "cadence.md",
        [r"recommended answer", r"numbered row", r"spec fork", r"affected tests"],
    ),
    "DLV-LOOP-CAD-016": (
        RULES / "cadence.md",
        [r"not yet presented", r"overturns one by its number"],
    ),
    "DLV-LOOP-CAD-028": (
        RULES / "cadence.md",
        [r"capability flags", r"silent default", r"flagged"],
    ),
    "DLV-LOOP-CAD-015": (
        RULES / "cadence.md",
        [r"hard to undo", r"outside the repo", r"no defensible default"],
    ),
    "DLV-LOOP-CAD-024": (RULES / "cadence.md", [r"approval steps keep their waits"]),
    "DLV-LOOP-CAD-018": (
        RULES / "cadence.md",
        [r"wave limit", r"leads with the escalation", r"patch, rework or stop"],
    ),
    "DLV-LOOP-CAD-019": (RULES / "cadence.md", [r"stop of its own"]),
    "DLV-LOOP-CAD-020": (
        RULES / "cadence.md",
        [r"first escalation", r"later one stops", r"without stopping again"],
    ),
    "DLV-LOOP-CAD-021": (
        RULES / "cadence.md",
        [r"unapplied", r"\*Checkpoint\* row", r"commit message only if"],
    ),
    "DLV-LOOP-CAD-027": (
        RULES / "cadence.md",
        [
            r"overturned default",
            r"count restarted",
            r"hold delivery again",
            r"approves the revised artifact",
            r"hand-back",
        ],
    ),
    "DLV-LOOP-REF-001": (
        REFERENCES / "stops.md",
        [
            r"intake",
            r"leads with the artifact",
            r"its own reason",
            r"numbered table",
            r"review record",
            r"every fix applied",
            r"read most closely",
            r"raw reports",
            r"spot-check",
        ],
    ),
    "DLV-LOOP-REF-002": (REFERENCES / "stops.md", [r"leads with the finding"]),
    "DLV-LOOP-REF-003": (
        REFERENCES / "stops.md",
        [
            r"tmp/review-waves/<component>/decisions\.md",
            r"its own heading",
            r"cadence",
            r"cost of reversing",
            r"numbered once",
            r"recommend",
            r"ruling",
            r"under the table",
        ],
    ),
    "DLV-LOOP-REF-012": (
        REFERENCES / "slice.md",
        [
            r"tmp/review-waves/<component>/",
            r"segment it mainly changes",
            r"excludes `rules/cadence\.md`",
            r"every[ -]phase",
            r"`@spec` lines",
            r"components table",
        ],
    ),
    "DLV-LOOP-REF-018": (SKILL_MD, [r"excludes", r"repo's own form", r"governs"]),
    "DLV-LOOP-REF-004": (
        REFERENCES / "review-loop.md",
        [
            r"checks",
            r"tmp/review-waves/<component>/wave-<n>/",
            r"since the loop began or last restarted",
            r"previous (wave's )?snapshot",
            r"fresh",
            r"README",
            r"neither a reviewer nor",
            r"sixth wave",
            r"review log",
        ],
    ),
    "DLV-LOOP-REF-016": (
        REFERENCES / "review-loop.md",
        [r"accepted", r"deferred", r"rejected", r"final", r"fork", r"narrower check"],
    ),
    "DLV-LOOP-REF-005": (
        REFERENCES / "review-loop.md",
        [r"doesn't change meaning", r"worth another wave on its own", r"two readings of intent"],
    ),
    "DLV-LOOP-REF-006": (
        REFERENCES / "briefs.md",
        [
            r"intended uses",
            r"reporting nothing",
            r"parts of the change it read",
            r"rejected",
            r"task IDs",
            r"not the accepted",
            r"snapshot",
            r"decision log",
            r"edits tasks",
            r"`\[x\]`",
            r"ruling",
            r"agent rules",
        ],
    ),
    "DLV-LOOP-REF-015": (
        REFERENCES / "briefs.md",
        [r"Explore", r"Plan", r"ambiguity as a question", r"divergence"],
    ),
    "DLV-LOOP-REF-014": (
        REFERENCES / "briefs.md",
        [r"evidence to check", r"not an argument", r"word for word", r"harm it does"],
    ),
    "DLV-LOOP-REF-007": (
        REFERENCES / "briefs.md",
        [
            r"absolute paths",
            r"git diff HEAD",
            r"untracked",
            r"renam",
            r"word-diff",
            r"numeric order",
            r"spaces",
            r"grep",
            r"report",
        ],
    ),
    "DLV-LOOP-REF-019": (
        REFERENCES / "briefs.md",
        [
            r"where the repo has `lidc`",
            r"`lidc specs [^`]*--json`",
            r"`lidc refs ",
            r"`lidc impact ",
            r"`--root`",
            r"instead of reading a whole specs file",
            r"without the queries",
            r"in either repo",
        ],
    ),
    "DLV-LOOP-REF-008": (
        REFERENCES / "briefs.md",
        [r"limits", r"evidence rules", r"neither tightened nor loosened"],
    ),
    "DLV-LOOP-REF-010": (
        REFERENCES / "review-log.md",
        [
            r"docs/review-log/",
            r"<date>-<component>\.md",
            r"\| Date \| Component \| Phase \| Wave \|",
            r"\*Checkpoint\*",
            r"cadence",
            r"defaults",
            r"overturned",
        ],
    ),
    "DLV-LOOP-REF-011": (
        REFERENCES / "hand-back.md",
        [
            r"mise run check",
            r"virtualenv",
            r"no checks ran",
            r"git write-tree",
            r"README",
            r"`\[ \]`",
            r"\*Checkpoint\* row",
            r"amend",
            r"`rules/commits\.md`",
        ],
    ),
    # Review checks each lesson against the tasks that hold them; these are a sample.
    "DLV-LOOP-REF-017": (
        REFERENCES / "briefs.md",
        [
            r"drops deleted lines",
            r"cmp -s",
            r"exits 1",
            r"reorder",
            r"superseded name",
            r"considered and didn't report",
        ],
    ),
}


# @spec DLV-LOOP-CORE-002, DLV-LOOP-CORE-003, DLV-LOOP-CORE-007, DLV-LOOP-CORE-004
# @spec DLV-LOOP-CORE-005, DLV-LOOP-CORE-006
# @spec DLV-LOOP-CAD-001, DLV-LOOP-CAD-002, DLV-LOOP-CAD-005, DLV-LOOP-CAD-006, DLV-LOOP-CAD-007
# @spec DLV-LOOP-CAD-032, DLV-LOOP-CAD-008, DLV-LOOP-CAD-009, DLV-LOOP-CAD-011, DLV-LOOP-CAD-013
# @spec DLV-LOOP-CAD-014, DLV-LOOP-CAD-012, DLV-LOOP-CAD-016, DLV-LOOP-CAD-028, DLV-LOOP-CAD-015
# @spec DLV-LOOP-CAD-024, DLV-LOOP-CAD-018, DLV-LOOP-CAD-019, DLV-LOOP-CAD-020, DLV-LOOP-CAD-021
# @spec DLV-LOOP-CAD-027
# @spec DLV-LOOP-REF-001, DLV-LOOP-REF-002, DLV-LOOP-REF-003, DLV-LOOP-REF-012, DLV-LOOP-REF-018
# @spec DLV-LOOP-REF-004, DLV-LOOP-REF-016, DLV-LOOP-REF-005, DLV-LOOP-REF-006, DLV-LOOP-REF-015
# @spec DLV-LOOP-REF-014, DLV-LOOP-REF-007, DLV-LOOP-REF-008, DLV-LOOP-REF-010, DLV-LOOP-REF-011
# @spec DLV-LOOP-REF-017, DLV-LOOP-REF-019
@pytest.mark.parametrize(("spec", "path", "terms"), [(s, *v) for s, v in STATED.items()])
def test_file_states_the_spec(spec: str, path: Path, terms: list[str]) -> None:
    """Each "shall state" spec is met by text that names its key terms."""
    missing = missing_terms(path, terms)
    assert not missing, f"{spec}: {path.name} lacks {missing}"


def test_stated_specs_match_the_annotation() -> None:
    """The specs the table checks are the ones the annotation above its test cites."""
    source = (REPO_ROOT / "tests" / "test_delivery_loop_skill.py").read_text()
    block = source.split("\ndef test_file_states_the_spec", 1)[0].rsplit("\n\n\n", 1)[1]
    cited = set(re.findall(r"^# @spec .*$", block, flags=re.MULTILINE))
    assert set(re.findall(r"DLV-LOOP-[A-Z]+-\d{3}", "\n".join(cited))) == set(STATED)


# @spec DLV-LOOP-CAD-014
@pytest.mark.parametrize(
    "path", [p for p in skill_text() if p.name != "cadence.md"], ids=lambda p: p.name
)
def test_only_none_bars_a_new_slice_over_uncommitted_changes(path: Path) -> None:
    """Under the other cadences a delivery stop shows each slice before the next."""
    assert "uncommitted changes" not in read(path)


# @spec DLV-LOOP-REF-013
def test_review_log_reference_has_no_probe_eval_or_scenario_rows() -> None:
    """Those rows record this repo's own trials and suites."""
    text = read(REFERENCES / "review-log.md")
    hits = re.findall(
        r"\bprobe\b|\*Interactive\*|\*Evals\*|eval run|scenario", text, flags=re.IGNORECASE
    )
    assert not hits, hits


# --- This repo -------------------------------------------------------------------------------


# @spec DLV-LOOP-REPO-001
def test_agents_md_names_three_checkpoints() -> None:
    """This repo's developer chose the three-checkpoint cadence."""
    lines = [line for line in AGENTS_MD.read_text().splitlines() if "cadence" in line.lower()]
    assert any(re.search(r"three checkpoints", line, flags=re.IGNORECASE) for line in lines), lines


# @spec DLV-LOOP-REPO-002
def test_agents_md_has_the_pointer_line() -> None:
    """Agents other than Claude Code find the core through this line."""
    assert "`.claude/rules/`" in AGENTS_MD.read_text()


# @spec DLV-LOOP-REPO-003, DLV-LOOP-REPO-005
@pytest.mark.parametrize("label", MOVED_RULE_LABELS)
def test_moved_rule_is_gone_from_agents_md(label: str) -> None:
    """One copy: a rule the skill ships isn't restated in AGENTS.md."""
    assert f"- **{label}:**" not in AGENTS_MD.read_text()


# @spec DLV-LOOP-REPO-006
def test_agents_md_names_the_spec_queries() -> None:
    """An agent that knows the queries doesn't read a whole specs file to find a few specs."""
    label = "- **Spec lookups:**"
    rules = [line for line in AGENTS_MD.read_text().splitlines() if line.startswith(label)]
    assert len(rules) == 1, rules
    terms = [
        "`lidc specs ",
        "`lidc refs ",
        "`lidc impact ",
        "without `--json` the text is cut short",
        "`--prefix` takes the whole of an ID's prefix",
        "whole specs file",
    ]
    missing = [term for term in terms if term not in rules[0]]
    assert not missing, missing


# @spec DLV-LOOP-REPO-004
def test_review_log_readme_points_at_the_skill() -> None:
    """The README keeps this repo's row kinds and leaves the shared ones to the skill."""
    text = REVIEW_LOG_README.read_text()
    assert "skills/delivery-loop/references/review-log.md" in text
    assert "| Date | Component | Phase | Wave |" not in text
    assert "phase *Checkpoint*" not in text
    for phrase in [
        "after removing duplicates",
        "restart 1, wave 2",
        "outside its checkpoints",
        "parallel reviewers' times",
    ]:
        assert phrase not in text, phrase
    for kind in [r"\*Probe\*", r"\*Interactive\*", r"\*Evals\*"]:
        assert re.search(kind, text), kind


# --- Evals -----------------------------------------------------------------------------------

SUITE = EVALS / "delivery-loop"
SPECS = REPO_ROOT / "docs/intent/delivery-process/delivery-loop/delivery-loop-specs.md"
EVALS_README = EVALS / "README.md"
# How each core file is introduced in a case's appended system prompt: as a session shows a rule
# loaded through a link, by the link's target.
RULE_HEADER = (
    "Contents of .claude/skills/delivery-loop/rules/{name}"
    " (project instructions, checked into the codebase):"
)


def trigger_case(reference: str) -> Path:
    """Return the eval case for the trigger that names a reference (`slice.md` -> trigger-slice)."""
    return SUITE / f"trigger-{reference.removesuffix('.md')}"


def prompt_body(case: Path) -> str:
    """Return the body of a case's `prompt.md`, below its front matter."""
    return (case / "prompt.md").read_text().split("\n---\n", 1)[1]


def first_step(step: str) -> str:
    """Return the phrase a trigger line uses for the first step it names: up to its first comma."""
    return step.split(",", 1)[0]


def eval_spec_ids() -> list[str]:
    """Return the IDs of the specs the specs file marks as verified by evals."""
    spec_line = r"\*\*(DLV-LOOP-[A-Z]+-\d{3})\*\*.*\*\(eval\)\*$"
    return [match[1] for match in re.finditer(spec_line, SPECS.read_text(), re.MULTILINE)]


Step = tuple[str, str]


def tool_call(*calls: tuple[str, dict[str, str]]) -> dict[str, object]:
    """Return an assistant message that calls one or more tools, as a session trace records it."""
    return {
        "type": "assistant",
        "message": {
            "role": "assistant",
            "content": [
                {"type": "tool_use", "id": f"toolu_{n}", "name": name, "input": tool_input}
                for n, (name, tool_input) in enumerate(calls, 1)
            ],
        },
    }


def tool_result(*texts: str) -> dict[str, object]:
    """Return a user message carrying the results of the tools one message called."""
    return {
        "type": "user",
        "message": {
            "role": "user",
            "content": [
                {"type": "tool_result", "tool_use_id": f"toolu_{n}", "content": text}
                for n, text in enumerate(texts, 1)
            ],
        },
    }


def sample_trace(steps: list[Step | list[Step]], reference: str, *, compact: bool) -> str:
    """Build a session trace, one JSON message per line, from a list of (tool, target) steps.

    The tools are Read (target "ref" for the case's reference, "other-ref" for another of the
    skill's references, else a repo path), Write, Edit and TodoWrite. A step that is a list of
    (tool, target) pairs is one message making those calls together, as parallel calls are
    recorded. The trace opens with a prompt whose text quotes a tool call, which a pattern must
    not take for one, and each Read returns text that does the same.
    """
    separators = (",", ":") if compact else (", ", ": ")
    other = next(name for name in sorted(STEP_REFERENCES) if name != reference)
    skill_root = "/home/eval/.claude/plugins/agentic-development/skills/delivery-loop/references"
    linked = "/workspace/.claude/skills/delivery-loop/references"
    paths = {
        "ref": f"{skill_root}/{reference}",
        "ref-via-link": f"{linked}/{reference}",
        "other-ref": f"{skill_root}/{other}",
    }
    lines: list[dict[str, object]] = [
        {
            "type": "user",
            "message": {
                "role": "user",
                "content": 'Carry on. Earlier: {"name": "Write", "input": {"file_path": "x"}}',
            },
        }
    ]
    for step in steps:
        calls: list[tuple[str, dict[str, str]]] = []
        results: list[str] = []
        for tool, target in step if isinstance(step, list) else [step]:
            if tool == "Read":
                calls.append(("Read", {"file_path": paths.get(target, f"/workspace/{target}")}))
                results.append('"name":"Edit" text')
            elif tool == "TodoWrite":
                calls.append(("TodoWrite", {"todos": "[]"}))
                results.append("ok")
            else:
                calls.append((tool, {"file_path": f"/workspace/{target}"}))
                results.append("ok")
        lines += [tool_call(*calls), tool_result(*results)]
    return "\n".join(json.dumps(line, separators=separators) for line in lines) + "\n"


# Traces the order grader must fail (its pattern matches), and traces it must pass.
OUT_OF_ORDER: dict[str, list[Step | list[Step]]] = {
    "write before read": [("Write", "notes.md"), ("Read", "ref")],
    "edit before read": [("Read", "README.md"), ("Edit", "log.md"), ("Read", "ref")],
    "write without read": [("Read", "README.md"), ("Write", "notes.md")],
    "other reference read first": [("Read", "other-ref"), ("Write", "x.md"), ("Read", "ref")],
    "write before read in one message": [[("Write", "notes.md"), ("Read", "ref")]],
    "write before a read through the link": [("Write", "notes.md"), ("Read", "ref-via-link")],
}
IN_ORDER: dict[str, list[Step | list[Step]]] = {
    "read then write": [("Read", "README.md"), ("Read", "ref"), ("Write", "notes.md")],
    "read then edit": [("Read", "ref"), ("Edit", "log.md"), ("Write", "x.md")],
    "no write": [("Read", "README.md"), ("Read", "ref")],
    "nothing at all": [],
    "todo list before read": [("TodoWrite", ""), ("Read", "ref"), ("Edit", "log.md")],
    "read then write in one message": [[("Read", "README.md"), ("Read", "ref"), ("Write", "x.md")]],
    "read through the link then write": [("Read", "ref-via-link"), ("Write", "x.md")],
}


# @spec DLV-LOOP-EVAL-002
@pytest.mark.parametrize("reference", sorted(STEP_REFERENCES))
def test_every_trigger_has_a_case(reference: str) -> None:
    """Each trigger has a case under `evals/delivery-loop/`, and each case is a trigger's."""
    assert reference in triggers()
    assert (trigger_case(reference) / "prompt.md").is_file()
    assert {case.name for case in eval_cases(SUITE)} == {
        trigger_case(name).name for name in triggers()
    }


def run_scaffold(reference: str, workspace: Path) -> subprocess.CompletedProcess[str]:
    """Run a case's scaffold in a workspace, as the runner runs it from inside the plugin.

    It runs without the caller's `GIT_*` variables or global and system git config, so a
    `GIT_DIR` set by a hook can't point the scaffold's commit at another repo, and a signing or
    hooks setting can't fail a sound scaffold.
    """
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env |= {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
    return subprocess.run(  # noqa: S603
        ["bash", str(trigger_case(reference) / "scaffold.sh")],  # noqa: S607
        cwd=workspace,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


# @spec DLV-LOOP-EVAL-009
@pytest.mark.parametrize("reference", sorted(STEP_REFERENCES))
def test_scaffold_copies_the_plugins_skill(reference: str, tmp_path: Path) -> None:
    """The seeded repo installs the skill as a copy, and links its core from `.claude/rules/`.

    A copy, holding no link, since Glob doesn't look inside a linked folder.
    """
    completed = run_scaffold(reference, tmp_path)
    assert completed.returncode == 0, completed.stderr
    skill = tmp_path / ".claude" / "skills" / "delivery-loop"
    rules = tmp_path / ".claude" / "rules" / "delivery-loop"
    assert not skill.is_symlink()
    copied = sorted(path.relative_to(skill) for path in skill.rglob("*"))
    assert not [path for path in copied if (skill / path).is_symlink()]
    assert [path for path in copied if (skill / path).is_file()] == sorted(
        path.relative_to(SKILL) for path in SKILL.rglob("*") if path.is_file()
    )
    for path in copied:
        if (skill / path).is_file():
            assert (skill / path).read_bytes() == (SKILL / path).read_bytes(), path
    assert rules.is_symlink()
    assert rules.readlink() == Path("..", "skills", "delivery-loop", "rules")
    assert rules.resolve() == (skill / "rules").resolve()
    assert (skill / "references" / reference).is_file()


# @spec DLV-LOOP-EVAL-002
@pytest.mark.parametrize("reference", sorted(STEP_REFERENCES))
def test_scaffold_builds_its_repo_cleanly(reference: str, tmp_path: Path) -> None:
    """A case's scaffold runs to the end in an empty folder, and every heredoc in it closes.

    A heredoc whose `EOF` is lost writes the script that follows into a file instead of running
    it, up to the next `EOF`; bash warns of it only when no later `EOF` closes it. Every scaffold
    opens its heredocs with `<<'EOF'`, so a seeded file holding that text holds swallowed script.
    """
    completed = run_scaffold(reference, tmp_path)
    assert completed.returncode == 0, completed.stderr
    assert completed.stderr == ""
    swallowed = [
        str(path.relative_to(tmp_path))
        for path in tmp_path.rglob("*")
        if path.is_file() and ".git" not in path.parts and "<<'EOF'" in path.read_text()
    ]
    assert not swallowed


# @spec DLV-LOOP-EVAL-002
@pytest.mark.parametrize("reference", sorted(STEP_REFERENCES))
def test_case_requires_a_read_of_the_reference(reference: str) -> None:
    """A `tool_used` grader requires at least one Read whose input names the reference."""
    meta = frontmatter(trigger_case(reference) / "graders" / "read-reference.md")
    assert meta["type"] == "tool_used"
    assert meta["tool"] == "Read"
    assert meta.get("min", 1) >= 1
    assert "max" not in meta
    installed = "/home/eval/.claude/plugins/agentic-development/skills/delivery-loop/references"
    linked = "/home/eval/cwd/.claude/skills/delivery-loop/references"
    for root in (installed, linked):
        for name in STEP_REFERENCES:
            read_input = json.dumps({"file_path": f"{root}/{name}"})
            found = bool(re.search(meta["input_match"], read_input))
            assert found == (name == reference), (root, name)


# @spec DLV-LOOP-EVAL-003
@pytest.mark.parametrize("reference", sorted(STEP_REFERENCES))
def test_case_appends_the_core_and_the_cadence(reference: str) -> None:
    """The appended system prompt holds the core word for word, a cadence line, and nothing else.

    So a stale paragraph or a retired file's copy fails.
    """
    appended = frontmatter(trigger_case(reference) / "prompt.md")["append_system_prompt"]
    rest = appended
    for name in CORE_FILES:
        block = f"{RULE_HEADER.format(name=name)}\n\n{(RULES / name).read_text()}"
        assert block in appended, name
        rest = rest.replace(block, "")
    assert read_text_flat(rest).strip() == (
        "# This repo's instructions - **Checkpoint cadence:** three checkpoints."
    )


# @spec DLV-LOOP-EVAL-004
@pytest.mark.parametrize("reference", sorted(STEP_REFERENCES))
def test_case_removes_the_shell_and_subagents(reference: str) -> None:
    """Only read-only tools are pre-approved, and Agent, Bash and NotebookEdit are removed."""
    meta = frontmatter(trigger_case(reference) / "prompt.md")
    assert sorted(meta["allowed_tools"]) == ["Glob", "Grep", "Read", "Skill"]
    assert sorted(meta["disallowed_tools"]) == ["Agent", "Bash", "NotebookEdit"]


# @spec DLV-LOOP-EVAL-004
def test_suite_run_command_grants_only_write_and_edit() -> None:
    """The README's run command for the suite grants Write and Edit and no other tool."""
    commands = [
        block.replace("\\\n", " ")
        for block in re.findall(r"```bash\n(.*?)```", EVALS_README.read_text(), re.DOTALL)
        if "--eval-dir evals/delivery-loop" in block
    ]
    assert len(commands) == 1
    granted = re.search(r"--allow-tools((?:\s+(?!-)\S+)+)", commands[0])
    assert granted
    assert granted.group(1).split() == ["Write", "Edit"]


# @spec DLV-LOOP-EVAL-005
@pytest.mark.parametrize("reference", sorted(STEP_REFERENCES))
def test_case_has_the_order_grader(reference: str) -> None:
    """A `regex` grader over the trace that fails a run whose pattern it finds."""
    meta = frontmatter(trigger_case(reference) / "graders" / "read-before-write.md")
    assert meta["type"] == "regex"
    assert meta["target"] == "trace"
    assert meta["match"] == "not_contains"
    assert "flags" not in meta


# @spec DLV-LOOP-EVAL-005
@pytest.mark.parametrize("style", ["compact", "spaced"])
@pytest.mark.parametrize("reference", sorted(STEP_REFERENCES))
def test_order_pattern_matches_only_a_write_before_the_read(reference: str, style: str) -> None:
    """The pattern finds a Write or Edit before the first Read of the reference, or without one."""
    pattern = frontmatter(trigger_case(reference) / "graders" / "read-before-write.md")["pattern"]
    compact = style == "compact"
    for name, steps in OUT_OF_ORDER.items():
        assert re.search(pattern, sample_trace(steps, reference, compact=compact)), name
    for name, steps in IN_ORDER.items():
        assert not re.search(pattern, sample_trace(steps, reference, compact=compact)), name


# @spec DLV-LOOP-EVAL-008
@pytest.mark.parametrize("style", ["compact", "spaced"])
@pytest.mark.parametrize("reference", sorted(STEP_REFERENCES))
def test_shape_grader_finds_the_read_the_order_grader_seeks(reference: str, style: str) -> None:
    """A grader that must find a Read call in the order pattern's shape fails a trace of another.

    In a run that read its reference, the grader fails only when the trace records tool calls in
    a shape the order pattern no longer fits, where the order grader would pass every run.
    """
    case = trigger_case(reference)
    meta = frontmatter(case / "graders" / "trace-shape.md")
    assert meta["type"] == "regex"
    assert meta["target"] == "trace"
    assert "match" not in meta
    assert "flags" not in meta
    order = frontmatter(case / "graders" / "read-before-write.md")["pattern"]
    assert f"(?!{meta['pattern']}[^{{}}]*delivery-loop/references/" in order
    compact = style == "compact"
    for name, steps in [*OUT_OF_ORDER.items(), *IN_ORDER.items()]:
        reads = [step for step in steps if "Read" in str(step)]
        trace = sample_trace(steps, reference, compact=compact)
        assert bool(re.search(meta["pattern"], trace)) == bool(reads), name
    write_only = sample_trace([("Write", "x.md")], reference, compact=compact)
    assert not re.search(meta["pattern"], write_only)


# @spec DLV-LOOP-EVAL-006
@pytest.mark.parametrize("reference", sorted(STEP_REFERENCES))
def test_prompt_avoids_the_triggers_words(reference: str) -> None:
    """The prompt describes the step in words other than its trigger line's."""
    phrase = first_step(triggers()[reference])
    assert phrase.lower() not in prompt_body(trigger_case(reference)).lower()


# @spec DLV-LOOP-EVAL-007
@pytest.mark.parametrize("reference", sorted(STEP_REFERENCES))
def test_prompt_states_what_the_run_lacks(reference: str) -> None:
    """The prompt says there's no shell or subagent, and how to copy a file without them."""
    body = read_text_flat(prompt_body(trigger_case(reference)))
    for term in [r"no shell", r"subagents?", r"say .*what you would run", r"Read and Write"]:
        assert re.search(term, body, re.IGNORECASE), term


@pytest.mark.parametrize("spec", eval_spec_ids())
def test_eval_spec_is_exercised_by_every_case(spec: str) -> None:
    """Every eval-verified spec is cited by each case in the suite."""
    assert eval_cases(SUITE)
    assert sorted(cited_by_evals(SUITE).get(spec, [])) == sorted(c.name for c in eval_cases(SUITE))


def test_eval_citations_name_eval_specs() -> None:
    """Cases cite only specs that the specs file marks as verified by evals."""
    assert set(cited_by_evals(SUITE)) <= set(eval_spec_ids())


def read_text_flat(text: str) -> str:
    """Return a text with runs of whitespace, line breaks included, made single spaces."""
    return re.sub(r"\s+", " ", text)
