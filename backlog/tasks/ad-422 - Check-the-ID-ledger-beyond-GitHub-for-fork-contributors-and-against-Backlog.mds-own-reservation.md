---
id: AD-422
title: >-
  Check the ID ledger beyond GitHub, for fork contributors, and against
  Backlog.md's own reservation
status: To Do
assignee: []
created_date: '2026-12-05T05:29:28Z'
labels: []
milestone: m-1
dependencies:
  - AD-420
priority: low
type: spike
ordinal: 84000
references:
  - docs/intent/task-tracker/task-tracker-design.md
  - docs/prior-art/2026-12-04-task-ids-across-clones.md
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f08d104a-880d-4bae-a43f-629c98f2b352
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The ID ledger (docs/intent/task-tracker/task-tracker-design.md, Task IDs) rests on GitHub accepting pushes to refs/task-tracker/ids and checking the lease, which edpa reports but no one here has tested; other forges are untested; a contributor whose origin is a fork reserves nowhere the guard looks; and Backlog.md plans its own shared-ref reservation (its BACK-760), which may span clones later; whether to offer the ledger upstream as BACK-760's cross-clone step is part of the same question. Open Questions item 6 of the task-tracker LLD.
<!-- SECTION:DESCRIPTION:END -->
