"""Structure tests of the delivery-loop skill and of this repo's move onto it.

A spec that says a file "shall state" something is checked here by the key terms the file must
name; review checks that the words say it one way.
"""

from __future__ import annotations

import re
from typing import TYPE_CHECKING

import pytest

from tests.support import REPO_ROOT, SKILLS, frontmatter

if TYPE_CHECKING:
    from pathlib import Path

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
# @spec DLV-LOOP-REF-017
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
