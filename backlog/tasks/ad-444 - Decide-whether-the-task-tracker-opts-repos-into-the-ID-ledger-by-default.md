---
id: AD-444
title: Decide whether the task tracker opts repos into the ID ledger by default
status: To Do
assignee: []
created_date: '2026-12-06T21:27:40Z'
labels:
  - loose-end
milestone: m-1
dependencies:
  - AD-421
  - AD-422
references:
  - docs/intent/task-tracker/task-tracker-design.md
priority: low
type: decision
ordinal: 90000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f08d104a-880d-4bae-a43f-629c98f2b352
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The ID ledger (task-tracker LLD, Task IDs) is opt-in by id_ledger: true in the focus file, off by default. Once it is built and checked beyond GitHub, decide whether the task tracker turns it on by default, for new repos or for all; that would mean updating the opt-in Decisions row, TASK-FOCUS-010 and the template's starting focus file.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 the LLD's "How a repo opts in" Decisions row records the ruling
<!-- AC:END -->
