---
id: AD-425
title: Decide whether this repo keeps an ID ledger
status: To Do
assignee: []
created_date: '2026-12-05T05:39:05Z'
labels: []
milestone: m-1
dependencies:
  - AD-421
  - AD-431
priority: low
type: decision
ordinal: 85000
references:
  - docs/intent/task-tracker/task-tracker-design.md
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f08d104a-880d-4bae-a43f-629c98f2b352
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The task-tracker LLD (docs/intent/task-tracker/task-tracker-design.md, Task IDs) lets a repo opt in to reserving task IDs from a ledger on origin, by setting id_ledger: true in backlog/focus.yml and running mise run ids -- init, which pushes the ledger ref. Both steps are the developer's: agents never edit the focus file, and init pushes to origin. Decide whether this repo opts in, and if so do both once AD-420, AD-421 and AD-431 have landed (before AD-431, tasks the session wrap-up creates would go unreserved and fail the guard).
<!-- SECTION:DESCRIPTION:END -->
