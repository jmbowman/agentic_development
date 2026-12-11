---
id: AD-466
title: Mark in-progress tasks that are no longer ready in the brief
status: To Do
assignee: []
created_date: '2026-12-09T00:32:02Z'
labels:
  - loose-end
dependencies: []
priority: low
type: feature
ordinal: 104000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: d6d9be4f-0b4a-455e-9680-287233bd92c5
    role: created
    date: '2026-12-08'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The brief lists tasks in progress without saying whether each is still ready. When a blocker of an in-progress task reopens (a Jira issue reopened, a gh: issue reopened) or a back end starts answering unreadable, the task drops out of next but the brief still lists it as in progress, unmarked, so the agent or developer working on it isn't told it is now blocked. The board already marks a pin that isn't ready. Found by review wave 2 of AD-336 (finding U2); it was already true of gh: blockers before AD-336. Why it matters: work continues on a task whose blocker came back. Why an agent: a small LLD and spec change to the brief (TASK-CMD-022).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The task-tracker LLD and specs say how the brief marks an in-progress task that isn't ready, and with what it waits on
<!-- AC:END -->
