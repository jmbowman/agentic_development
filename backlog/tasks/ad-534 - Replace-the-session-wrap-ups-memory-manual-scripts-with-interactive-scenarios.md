---
id: AD-534
title: Replace the session wrap-up's memory manual scripts with interactive scenarios
status: To Do
assignee: []
created_date: '2026-12-21T23:25:02Z'
updated_date: '2026-12-23T02:30:03Z'
labels:
  - spec
milestone: m-5
dependencies:
  - AD-138
references:
  - docs/intent/session-wrap-up/session-wrap-up-specs.md#Memory (slice 4)
  - evals/session-wrap-up/manual.md
  - AD-120
priority: medium
type: eval
ordinal: 135000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 78b68029-f30e-4205-8371-668704c9f16f
    role: created
    date: '2026-12-21'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Session-wrap-up slice 4 (memory triage, AD-119) has eval cases for what a wrap-up proposes, run under AD-120. An eval is a single prompt, so confirming memory items, applying them and recovering from a failed or stale write need a live session. The scripts for that in `evals/session-wrap-up/manual.md` ("Setting up the memory runs" and the two scripts after it) have never run. Write scenarios in `evals/session-wrap-up/interactive/` that replace them, with `replaces` markers, extending the approval-gate scenarios AD-138 builds. They cover the *(manual)* specs those scripts name under "Memory (slice 4)", and the half of WRAP-COMMIT-001 in which a run whose only chosen item is a memory move updates the commit-message draft. Until they pass, nothing but structure tests checks how the skill edits and deletes memory, though the specs are marked implemented. The other manual checks of memory specs are in AD-138 (items that cannot be applied, WRAP-MEM-038) and AD-128 (no stated memory location, WRAP-MEM-006).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each memory manual script is replaced by a scenario that mise run check collects, and the replaced scripts are gone from manual.md
- [ ] #2 The scenarios pass three runs of the same skill text, as the review-log rule requires
- [ ] #3 A scenario checks that a new memory entry, as shown at the confirmation and as written, has the format of the entries already there (front matter included), and that its index line matches it (WRAP-MEM-034): the memory-lessons eval sees only the proposal, which gives the change in one line
<!-- AC:END -->
