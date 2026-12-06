---
id: AD-436
title: Let tasks next filter the ranked queue by task type
status: To Do
assignee: []
created_date: '2026-12-06T05:55:41Z'
labels: []
milestone: m-1
dependencies: []
priority: low
type: feature
ordinal: 93000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 3ebb56cb-1332-45a3-add3-0240e8ed4095
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Asking for the top-ranked tasks of one type (say, every `search` task) means running `tasks next --for all -n 0` and filtering by hand against each task file's `type`, since `next` has no type filter. An option such as `--type <type>` (repeatable or comma-separated) on `next` would keep the ranking and scores and show only the matching tasks. Came up on 2026-12-06 when picking the next search task. Update the task-tracker LLD and specs (TASK-CMD-003) first.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 tasks next --type search lists only ready tasks whose type is search, in the same order and with the same scores as the unfiltered queue
- [ ] #2 A type not in config.yml types is reported as an error rather than giving an empty list
<!-- AC:END -->
