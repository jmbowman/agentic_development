---
id: AD-434
title: Say how renumbering a task treats its subtasks
status: To Do
assignee: []
created_date: '2026-12-06T00:52:05Z'
labels: []
milestone: m-1
dependencies: []
priority: low
type: feature
ordinal: 88000
performer: agent
agent_tier: moderate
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
The task-tracker skill's renumbering steps (TASK-SKILL-046; LLD docs/intent/task-tracker/task-tracker-design.md, The skill, Renumbering a task) rename a task's file, change its id and update references, but say nothing about its subtasks, whose IDs carry the parent's number (AD-50.1): left as they are they sit under the wrong number, and for a duplicate they can collide with the kept task's subtasks. The gap predates the ID ledger, which adds one more route into it (TASK-ID-025 via parent_task_id). Say whether subtasks move under the new number (files, id lines, references), in the LLD bullet, TASK-SKILL-046 and the skill text. Found in the AD-327 design review (wave 9).
<!-- SECTION:DESCRIPTION:END -->
