---
id: AD-392
title: Check that every open or deferred spec is cited by an open task
status: To Do
assignee: []
created_date: '2026-11-30T17:54:13Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
priority: low
type: chore
ordinal: 68000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 70edc34e-2a3a-4ac7-9644-d1b762d9e41b
    role: created
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The repo rule says an open or deferred spec needs a task that cites its ID, but nothing checks it. Reviewers grep `backlog/tasks` for each ID, and the grep misses IDs that tasks cite as ranges in prose ("PRIOR-SRC-022 to PRIOR-SRC-026"). AD-13 asks for the same check; AD-472 would remove the need for range parsing by having tasks list spec IDs in full.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 `mise run check` fails when an open (`[ ]`) or deferred (`[D]`) spec ID in `docs/intent/` is cited by no open task
- [ ] #2 The check counts an ID inside a range written as "<ID> to <ID>"
<!-- AC:END -->
