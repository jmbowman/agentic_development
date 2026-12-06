---
id: AD-420
title: Build the ID ledger script and its tests
status: To Do
assignee: []
created_date: '2026-12-05T05:29:14Z'
labels: []
milestone: m-1
dependencies: []
priority: high
type: feature
ordinal: 82000
references:
  - docs/intent/task-tracker/task-tracker-design.md
  - docs/prior-art/2026-12-04-task-ids-across-clones.md
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f08d104a-880d-4bae-a43f-629c98f2b352
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Repos whose tasks are created on several machines need sequential task IDs that do not collide; the task-tracker LLD (docs/intent/task-tracker/task-tracker-design.md, Task IDs) designs an ID ledger in a ref on origin, reserved through a new skills/task-tracker/scripts/ids.py derived from edpa's _id_ledger.py (MIT). Build ids.py (init, reserve, check), including its reading of the focus file's id_ledger key, with tests that use a bare repository as origin and two or more clones. Specs: TASK-ID-001 to TASK-ID-042, TASK-FOCUS-010, TASK-SKILL-001. The task tool's lint of the id_ledger key (TASK-FOCUS-001, TASK-LINT-035) belongs to AD-5.2, which builds the focus file's reading and lint. The prior-art note docs/prior-art/2026-12-04-task-ids-across-clones.md has the source references.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 ids.py passes tests covering every TASK-ID spec, including concurrent reservations from separate processes against a bare origin
<!-- AC:END -->
