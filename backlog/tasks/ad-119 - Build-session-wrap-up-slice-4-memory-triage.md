---
id: AD-119
title: 'Build session-wrap-up slice 4: memory triage'
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-23T02:49:40Z'
labels:
  - spec
milestone: m-4
dependencies: []
references:
  - README.md#Status
  - WRAP-COMMIT-001
  - docs/intent/session-wrap-up/session-wrap-up-specs.md#Memory (slice 4)
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5af90670-4925-4893-9f63-86ccfe5510bf
    role: created
    date: '2026-11-04'
  - agent: claude-code
    id: da2581da-380d-47f8-8550-ee00c4dcc713
    role: worked
    date: '2026-11-13'
  - agent: claude-code
    id: e2e1731d-b15d-4175-95c9-431107d67c7b
    role: worked
    date: '2026-11-30'
  - agent: claude-code
    id: df49d0d2-8fbf-44bb-a91e-55f0ab7e26a8
    role: finished
    date: '2026-12-21'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Implement step 5 of the session-wrap-up skill: when the harness or developer states the memory directory, give each memory entry one verdict (keep, move, merge, retire), show keeps only as a count, propose moves as one item that adds the text to its repo home and removes the entry and index line, and skip memory with a note when no location is stated. Specs: the section "Memory (slice 4)" of the specs (WRAP-MEM-001 to WRAP-MEM-052; the verdicts defined in `skills/session-wrap-up/references/routing.md`). Walk it through LID with eval cases for the *(eval)* specs, manual scripts for every *(manual)* spec in that section, a structure test for WRAP-MEM-007, and make memory items selectable. Done when `mise run check` passes and the README status line no longer lists memory triage as to come.

A memory move writes a repo file and memory in one item, so it is an out-of-tree item, and the commit-message draft's condition (LLD Commit message; WRAP-COMMIT-001: "the run applied at least one in-tree item") doesn't fire on a run whose only chosen item is a move, though the move leaves a tracked edit. When memory items become selectable, widen that condition in the LLD and WRAP-COMMIT-001 to a run that changed at least one working-tree file that `git check-ignore` doesn't report as ignored, and update the skill's draft step to match.

**Why it matters:** Stops agent memory drifting away from the repo, moving durable intent into the arrow where every tool sees it.

**Why an agent:** specs are written; implementation and tests are agent work
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code e2e1731d-b15d-4175-95c9-431107d67c7b
created: 2026-12-20T21:10:30Z

---

From intent review wave 1 (finding FIT-4): before hand-back, bring the description and references in line with the specs as they now stand: name the section "Memory (slice 4)" (WRAP-MEM-001 to WRAP-MEM-051) instead of seven IDs, say manual scripts for every *(manual)* spec in it, and drop the stale line anchors (specs.md:256-264, design.md:295, design.md:316-327).

---

author: claude-code e2e1731d-b15d-4175-95c9-431107d67c7b
created: 2026-12-20T21:28:47Z

---

From intent review wave 2 (finding FIT-1): when memory items become selectable, change SKILL.md line 198 (it lists "an item for agent memory" as not selectable), and give two manual scripts in evals/session-wrap-up/manual.md another not-selectable case: step 7 of the confirmation script (for WRAP-GATE-047) and steps 1 to 3 of "Items that can't be applied" (for WRAP-GATE-016 and -040). Use a memory directory inside another repo (WRAP-MEM-038), or the user-level file whose path isn't known. The memory specs now run from WRAP-MEM-001 to WRAP-MEM-052.

---

author: claude-code e2e1731d-b15d-4175-95c9-431107d67c7b
created: 2026-12-21T04:14:30Z

---

From the session wrap-up of 2026-12-20, two things to settle before hand-back:
- docs/review-log/2026-12-20-session-wrap-up.md: the row for edge-case probe run 4 counts findings that repeat earlier rulings (four rejected by run 3, one already deferred); the review log's README says a run's repeats of earlier rulings are counted in no cell. Recount the row.
- WRAP-MEM-003 says a move "adds the entry's text" where WRAP-MEM-051 has it add "the fact as the session leaves it"; check whether 003 needs a word so the two read as one rule.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Built session-wrap-up slice 4, memory triage: SKILL.md step "4a. Triage memory" and the "Memory verdicts" section of references/routing.md carry WRAP-MEM-001 to WRAP-MEM-052 and the widened WRAP-COMMIT-001, all marked [x]; memory items are selectable except in a memory directory inside another repo. Verified by mise run check (4389 tests, including a structure test for WRAP-MEM-007 and the eval and manual coverage tests), the intent loop (three waves) and the delivery loop (fifteen waves: one escalation, ruled patch, and six resumptions for the fixes from the eval runs), with LLD probe runs between waves, and by the eight memory eval cases (AD-120): 15 of 16 runs on the final text passed whole, and the other gave every entry the right verdict. Risks: a run sometimes misses the report layout or its status line, a known limit; and the manual memory scripts, which cover confirming and applying memory items, have not run: AD-534, AD-138 and AD-128 cover them.
<!-- SECTION:FINAL_SUMMARY:END -->
