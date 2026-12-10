---
id: AD-13
title: Check that every open or deferred EARS spec is covered by a task
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-09T13:55:54Z'
labels:
  - surfaced
milestone: m-1
dependencies:
  - AD-5.2
references:
  - skills/task-tracker/scripts/tasks.py
  - docs/intent/
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Unimplemented `[ ]` and deferred `[D]` specs are backlog items that live outside the backlog. Add a check to `skills/task-tracker/scripts/tasks.py check`: every such spec ID under `docs/intent/` must appear in an open task's `references` or body, and a task that cites a spec now marked `[x]` is flagged as possibly done. Done when the check runs in `mise run check` and has tests. Tasks also cite specs as ranges in prose ("PRIOR-SRC-022 to PRIOR-SRC-026"), which a plain grep misses (this absorbs the former AD-392); AD-472 is the task-format change (spec IDs listed in full) that would make the check reliable without range parsing.

**Why it matters:** Keeps the spec files and the backlog from drifting apart.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 `mise run check` fails when an open (`[ ]`) or deferred (`[D]`) spec ID in `docs/intent/` is cited by no open task
- [ ] #2 The check counts an ID inside a range written as "<ID> to <ID>", unless AD-472 has made tasks list spec IDs in full first
- [ ] #3 An open task that cites a spec now marked `[x]` is flagged as possibly done
- [ ] #4 The checks have tests
<!-- AC:END -->
