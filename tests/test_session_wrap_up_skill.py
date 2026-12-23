"""Structure tests of the session wrap-up skill and its eval suite."""

from __future__ import annotations

import re

import pytest

from tests.support import EVALS, REPO_ROOT, SKILLS, cited_by_evals, eval_cases, frontmatter

SKILL = SKILLS / "session-wrap-up"
SKILL_MD = SKILL / "SKILL.md"
ROUTING = SKILL / "references" / "routing.md"
SUITE = EVALS / "session-wrap-up"
MANUAL = SUITE / "manual.md"
INTENT = REPO_ROOT / "docs" / "intent" / "session-wrap-up"
SPECS = INTENT / "session-wrap-up-specs.md"
DESIGN = INTENT / "session-wrap-up-design.md"
THIS_FILE = REPO_ROOT / "tests" / "test_session_wrap_up_skill.py"

# The slices whose specs are delivered. Each slice adds its number when it lands.
DELIVERED_SLICES = {"1", "2", "3a", "3b", "4", "5", "6", "7"}

SLICE_HEADING = r"^## .*\(slice (\d+[a-z]?)\)$"

FILTER_TESTS = ["reusable", "non-obvious", "stable", "actionable"]


def table_rows(text: str) -> list[list[str]]:
    """The cells of the first Markdown table in a text, header row included."""
    rows = []
    for line in text.splitlines():
        if line.startswith("|"):
            rows.append([cell.strip() for cell in line.strip().strip("|").split("|")])
        elif rows:
            break
    return [row for row in rows if not set("".join(row)) <= set("-: ")]


def delivered_spec_ids(marker: str) -> list[str]:
    """The IDs of the delivered slices' specs that carry a marker such as `eval` or `manual`."""
    ids: list[str] = []
    current_slice = ""
    for line in SPECS.read_text().splitlines():
        if heading := re.match(SLICE_HEADING, line):
            current_slice = heading.group(1)
        elif current_slice in DELIVERED_SLICES and line.endswith(f"*({marker})*"):
            spec = re.search(r"\*\*(WRAP-[A-Z]+-\d{3})\*\*", line)
            assert spec, line
            ids.append(spec.group(1))
    return ids


def design_roles() -> list[str]:
    """The routing roles, in the design's Routing roles table."""
    section = DESIGN.read_text().split("## Routing roles", 1)[1]
    return [row[0] for row in table_rows(section)[1:]]


# @spec WRAP-PKG-001
def test_skill_frontmatter_uses_only_agent_skills_fields() -> None:
    """Frontmatter limited to the spec's fields keeps the skill portable."""
    meta = frontmatter(SKILL_MD)
    assert sorted(meta) == ["description", "license", "name"]
    assert meta["name"] == "session-wrap-up" == SKILL.name
    assert 0 < len(meta["description"].strip()) <= 1024
    assert meta["license"] == "Apache-2.0"


# @spec WRAP-PKG-002
def test_skill_md_is_under_500_lines() -> None:
    """The Agent Skills spec asks for a short main file, with detail in references."""
    assert len(SKILL_MD.read_text().splitlines()) < 500


# @spec WRAP-PKG-003
def test_skill_md_links_exist() -> None:
    """Every file the skill links to is there to read, inside the skill."""
    links = [
        link
        for link in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", SKILL_MD.read_text())
        if not re.match(r"[a-z]+:", link)
    ]
    assert links
    inside = SKILL.resolve()
    missing = [
        link
        for link in links
        if not (SKILL / link).is_file() or not (SKILL / link).resolve().is_relative_to(inside)
    ]
    assert not missing, missing


# @spec WRAP-PKG-004
def test_skill_carries_its_files_and_license() -> None:
    """A copy of the skill in another repo keeps its references, license and notices."""
    assert ROUTING.is_file()
    assert (SKILL / "LICENSE.txt").read_text() == (REPO_ROOT / "LICENSE").read_text()
    assert (SKILL / "NOTICE").is_file()


# @spec WRAP-PKG-005
def test_notice_carries_each_adapted_source_license() -> None:
    """MIT and BSD-2-Clause require their full text with copies of adapted text."""
    notice = (SKILL / "NOTICE").read_text()
    for source in ["goagrawal-genai/wrap-up", "RyanPenn-coder/wrap-skill", "kdeldycke/dotfiles"]:
        assert source in notice, source
    # Two full MIT texts and one full BSD 2-Clause text, each with its copyright line.
    assert notice.count("MIT License") == 2
    assert notice.count("Permission is hereby granted") == 2
    assert notice.count('THE SOFTWARE IS PROVIDED "AS IS"') == 2
    assert notice.count("BSD 2-Clause License") == 1
    assert "Redistribution and use in source and binary forms" in notice
    assert 'PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"' in notice
    assert notice.count("Copyright") >= 3


# @spec WRAP-PKG-006
def test_routing_table_has_exactly_the_design_roles() -> None:
    """The skill routes by the same roles the design defines, no more and no fewer."""
    rows = table_rows(ROUTING.read_text().split("| Role | Holds | Default home |", 1)[1])
    assert sorted(row[0] for row in rows) == sorted(design_roles())


# @spec WRAP-PKG-007
@pytest.mark.parametrize("word", FILTER_TESTS)
def test_routing_states_the_lesson_filter(word: str) -> None:
    """The four filter tests are written down where the agent reads them."""
    assert re.search(rf"\b{word}\b", ROUTING.read_text(), flags=re.IGNORECASE)


# @spec WRAP-PKG-008
def test_skill_text_has_no_spec_annotations() -> None:
    """Annotations in skill text would load into the agent's context on every run.

    Hook scripts the skill ships aren't read by the agent, so they carry `@spec` like any code.
    """
    text = [SKILL_MD, *(SKILL / "references").glob("*")]
    annotated = [p for p in text if p.is_file() and "@spec" in p.read_text()]
    assert not annotated, annotated


TASKS_MD = SKILL / "references" / "tasks.md"
# What `references/tasks.md` must name for each part WRAP-TASK-025 lists.
TASKS_REFERENCE_TOKENS = {
    "which loose ends become task items": ["parked question", "deferred fix", "`Commit`", "`Send`"],
    "how to search for an existing task": ["`backlog search`", "archive", "`Done`"],
    "the keys and labels a task item gets": [
        "`decision`",
        "`human`",
        "`performer`",
        "`effort`",
        "`agent_tier`",
        "`priority_set_by`",
        "`sessions`",
        "`loose-end`",
        "`inference`",
    ],
    "the outbox draft format": ["`outbox/", "`target`", "`id`", "`dependencies`"],
    "the task tracker's rules for creating a task": ["`backlog task create`", "--comment"],
}


# @spec WRAP-TASK-025
@pytest.mark.parametrize(("part", "tokens"), sorted(TASKS_REFERENCE_TOKENS.items()))
def test_tasks_reference_covers_each_part(part: str, tokens: list[str]) -> None:
    """A repo without the task-tracker skill still gets the rules a task item depends on."""
    text = TASKS_MD.read_text()
    missing = [token for token in tokens if token not in text]
    assert not missing, f"{part}: {missing}"


def routing_section(heading: str) -> str:
    """The text of one `##` section of `references/routing.md`, without its heading line."""
    _, found, rest = ROUTING.read_text().partition(f"\n## {heading}\n")
    assert found, heading
    return rest.split("\n## ", 1)[0]


# What the memory section of `references/routing.md` must name for each verdict WRAP-MEM-007
# lists: the verdict's own bold term, the evidence it needs (none for keep), and what its item
# holds (keep has none).
MEMORY_VERDICT_TOKENS = {
    "keep": ["**keep", "no other verdict"],
    "move": ["**move", "host repo", "index line", "removes the entry"],
    "merge": ["**merge", "one statement", "survives", "index line"],
    "retire": ["**retire", "stale", "contradicted", "recorded elsewhere", "default branch"],
}


# @spec WRAP-MEM-007
@pytest.mark.parametrize(("verdict", "tokens"), sorted(MEMORY_VERDICT_TOKENS.items()))
def test_routing_defines_each_memory_verdict(verdict: str, tokens: list[str]) -> None:
    """The agent reads each verdict's evidence and item where it routes lessons."""
    text = routing_section("Memory verdicts")
    missing = [token for token in tokens if token not in text]
    assert not missing, f"{verdict}: {missing}"


def test_skill_links_the_memory_verdicts() -> None:
    """The memory step reaches the verdicts from the procedure it reads first."""
    assert "references/routing.md#memory-verdicts" in SKILL_MD.read_text()


def test_step_0_says_to_read_the_routing_rules() -> None:
    """The instruction to read the file comes before the first step that applies its rules."""
    step_0 = SKILL_MD.read_text().split("### 0. ")[1].split("### 1. ")[0]
    assert "read [routing.md](references/routing.md) from start to end" in step_0


def test_skill_links_the_tasks_reference() -> None:
    """The agent reaches the tasks reference from the procedure it reads first."""
    assert "references/tasks.md" in SKILL_MD.read_text()


def test_delivered_slices_have_specs() -> None:
    """The slice list in this file names slices the specs file defines."""
    assert set(re.findall(SLICE_HEADING, SPECS.read_text(), re.MULTILINE)) >= DELIVERED_SLICES


# @spec WRAP-PKG-009
@pytest.mark.parametrize("spec", delivered_spec_ids("eval"))
def test_eval_spec_is_exercised_by_an_eval_case(spec: str) -> None:
    """Every eval-verified spec of a delivered slice has a case in this skill's suite."""
    assert eval_cases(SUITE)
    assert spec in cited_by_evals(SUITE)


def test_eval_citations_name_eval_specs() -> None:
    """Eval cases cite only specs that the specs file marks as verified by evals."""
    eval_specs = set(delivered_spec_ids("eval"))
    stray = sorted(set(cited_by_evals(SUITE)) - eval_specs)
    assert not stray, stray


# @spec WRAP-RUN-008, WRAP-RUN-009, WRAP-RUN-013, WRAP-LES-027
@pytest.mark.parametrize("spec", delivered_spec_ids("manual"))
def test_manual_spec_is_in_the_manual_script(spec: str) -> None:
    """Every manually verified spec of a delivered slice has a step in the manual script."""
    assert spec in MANUAL.read_text()


# Evals and manual runs are run by hand, and lidc reads `@spec` only in test code. So this file
# cites every eval- and manual-verified spec of the delivered slices, here and on the manual
# test above, and the test below keeps those citations complete as slices are added.
# @spec WRAP-RUN-001, WRAP-RUN-002, WRAP-RUN-006, WRAP-RUN-007, WRAP-RUN-010, WRAP-RUN-011
# @spec WRAP-RUN-012, WRAP-RUN-014, WRAP-RUN-015
# @spec WRAP-RUN-003, WRAP-RUN-004, WRAP-RUN-005, WRAP-RUN-016, WRAP-RUN-017, WRAP-RUN-018
# @spec WRAP-RUN-019, WRAP-RUN-020, WRAP-RUN-021, WRAP-RUN-022, WRAP-RUN-023, WRAP-RUN-024
# @spec WRAP-RUN-025, WRAP-RUN-026, WRAP-RUN-027, WRAP-RUN-028, WRAP-RUN-029
# @spec WRAP-RULE-001, WRAP-RULE-002, WRAP-RULE-003, WRAP-RULE-004, WRAP-RULE-005
# @spec WRAP-RULE-006, WRAP-RULE-007, WRAP-RULE-008
# @spec WRAP-LES-001, WRAP-LES-002, WRAP-LES-003, WRAP-LES-004, WRAP-LES-005, WRAP-LES-006
# @spec WRAP-LES-007, WRAP-LES-008, WRAP-LES-009, WRAP-LES-010, WRAP-LES-011, WRAP-LES-012
# @spec WRAP-LES-017, WRAP-LES-018, WRAP-LES-019, WRAP-LES-020
# @spec WRAP-LES-013, WRAP-LES-014, WRAP-LES-015, WRAP-LES-016, WRAP-LES-021, WRAP-LES-022
# @spec WRAP-LES-023, WRAP-LES-024, WRAP-LES-025, WRAP-LES-026, WRAP-LES-028, WRAP-LES-029
# @spec WRAP-LES-030, WRAP-LES-031, WRAP-LES-032
# @spec WRAP-RPT-001, WRAP-RPT-002, WRAP-RPT-003, WRAP-RPT-004, WRAP-RPT-005, WRAP-RPT-006
# @spec WRAP-RPT-007, WRAP-RPT-008, WRAP-RPT-009, WRAP-RPT-010, WRAP-RPT-011, WRAP-RPT-012
# @spec WRAP-RPT-013, WRAP-RPT-014, WRAP-RPT-015
# @spec WRAP-LOOSE-001, WRAP-LOOSE-002, WRAP-LOOSE-003, WRAP-LOOSE-004, WRAP-LOOSE-005
# @spec WRAP-LOOSE-006, WRAP-LOOSE-007, WRAP-LOOSE-008, WRAP-LOOSE-009, WRAP-LOOSE-010
# @spec WRAP-LOOSE-011, WRAP-LOOSE-012, WRAP-LOOSE-013, WRAP-LOOSE-014, WRAP-LOOSE-015
# @spec WRAP-LOOSE-016, WRAP-LOOSE-017, WRAP-LOOSE-018, WRAP-LOOSE-019, WRAP-LOOSE-020
# @spec WRAP-RUN-030, WRAP-RUN-031, WRAP-RUN-032
# @spec WRAP-GATE-001, WRAP-GATE-002, WRAP-GATE-003, WRAP-GATE-004, WRAP-GATE-005, WRAP-GATE-006
# @spec WRAP-GATE-007, WRAP-GATE-008, WRAP-GATE-009, WRAP-GATE-010, WRAP-GATE-013, WRAP-GATE-014
# @spec WRAP-GATE-015, WRAP-GATE-016, WRAP-GATE-018, WRAP-GATE-019, WRAP-GATE-020, WRAP-GATE-021
# @spec WRAP-GATE-022, WRAP-GATE-023, WRAP-GATE-031, WRAP-GATE-035, WRAP-GATE-036, WRAP-GATE-040
# @spec WRAP-GATE-041, WRAP-GATE-042, WRAP-GATE-043, WRAP-GATE-044, WRAP-GATE-045, WRAP-GATE-046
# @spec WRAP-GATE-047, WRAP-GATE-048, WRAP-GATE-050, WRAP-GATE-052
# @spec WRAP-MEM-001, WRAP-MEM-002, WRAP-MEM-003, WRAP-MEM-004, WRAP-MEM-005, WRAP-MEM-006
# @spec WRAP-MEM-008, WRAP-MEM-009, WRAP-MEM-010, WRAP-MEM-011, WRAP-MEM-012, WRAP-MEM-013
# @spec WRAP-MEM-014, WRAP-MEM-015, WRAP-MEM-016, WRAP-MEM-017, WRAP-MEM-018, WRAP-MEM-019
# @spec WRAP-MEM-020, WRAP-MEM-021, WRAP-MEM-022, WRAP-MEM-023, WRAP-MEM-024, WRAP-MEM-025
# @spec WRAP-MEM-026, WRAP-MEM-027, WRAP-MEM-028, WRAP-MEM-029, WRAP-MEM-030, WRAP-MEM-031
# @spec WRAP-MEM-032, WRAP-MEM-033, WRAP-MEM-034, WRAP-MEM-035, WRAP-MEM-036, WRAP-MEM-037
# @spec WRAP-MEM-038, WRAP-MEM-039, WRAP-MEM-040, WRAP-MEM-041, WRAP-MEM-042, WRAP-MEM-043
# @spec WRAP-MEM-044, WRAP-MEM-045, WRAP-MEM-046, WRAP-MEM-047, WRAP-MEM-048, WRAP-MEM-049
# @spec WRAP-MEM-050, WRAP-MEM-051, WRAP-MEM-052
# @spec WRAP-SHIP-001, WRAP-SHIP-002, WRAP-SHIP-003, WRAP-SHIP-004, WRAP-SHIP-005, WRAP-SHIP-006
# @spec WRAP-SCR-001, WRAP-SCR-002, WRAP-SCR-003, WRAP-SCR-004, WRAP-SCR-005, WRAP-SCR-006
# @spec WRAP-SCR-007, WRAP-SCR-008
# @spec WRAP-COMMIT-001, WRAP-COMMIT-002, WRAP-COMMIT-003, WRAP-COMMIT-004, WRAP-COMMIT-005
# @spec WRAP-COMMIT-006
# @spec WRAP-NOTES-005, WRAP-NOTES-006, WRAP-NOTES-007, WRAP-NOTES-008, WRAP-NOTES-009
# @spec WRAP-NOTES-010, WRAP-NOTES-011, WRAP-NOTES-012, WRAP-NOTES-013, WRAP-NOTES-015
# @spec WRAP-NOTES-016, WRAP-NOTES-017, WRAP-NOTES-018, WRAP-NOTES-019, WRAP-NOTES-020
# @spec WRAP-NOTES-021, WRAP-NOTES-022, WRAP-NOTES-023, WRAP-NOTES-024, WRAP-NOTES-025
# @spec WRAP-NOTES-026
# @spec WRAP-TASK-001, WRAP-TASK-002, WRAP-TASK-003, WRAP-TASK-004, WRAP-TASK-005
# @spec WRAP-TASK-006, WRAP-TASK-007, WRAP-TASK-008, WRAP-TASK-009, WRAP-TASK-010
# @spec WRAP-TASK-011, WRAP-TASK-012, WRAP-TASK-013, WRAP-TASK-014, WRAP-TASK-015
# @spec WRAP-TASK-017, WRAP-TASK-018, WRAP-TASK-019, WRAP-TASK-020
# @spec WRAP-TASK-021, WRAP-TASK-022, WRAP-TASK-023, WRAP-TASK-024, WRAP-TASK-026
# @spec WRAP-TASK-027, WRAP-TASK-028, WRAP-TASK-029, WRAP-TASK-030
# @spec WRAP-XREPO-001, WRAP-XREPO-007, WRAP-XREPO-008, WRAP-XREPO-009, WRAP-XREPO-013
# @spec WRAP-XREPO-014, WRAP-XREPO-015, WRAP-XREPO-016, WRAP-XREPO-017, WRAP-RPT-016
@pytest.mark.parametrize("spec", delivered_spec_ids("eval") + delivered_spec_ids("manual"))
def test_hand_run_spec_is_cited_in_this_file(spec: str) -> None:
    """Lidc sees a citation for every delivered spec that only an eval or a manual run checks."""
    cited = re.findall(r"^# @spec (.+)$", THIS_FILE.read_text(), flags=re.MULTILINE)
    assert spec in ", ".join(cited)
