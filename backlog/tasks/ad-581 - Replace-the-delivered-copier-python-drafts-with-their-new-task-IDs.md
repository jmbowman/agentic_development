---
id: AD-581
title: Replace the delivered copier-python drafts with their new task IDs
status: To Do
assignee: []
created_date: '2026-12-31T00:16:35Z'
labels:
  - loose-end
milestone: m-1
dependencies: []
priority: medium
type: chore
ordinal: 160000
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 74fedf90-fc50-4ed3-b207-4e56020ec31c
    role: created
    date: '2026-12-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
agentic_development v0.4.0 was released on 2026-12-30, and a copier-python session then began turning the drafts in backlog/outbox/copier-python/ into tasks of its own backlog. It was asked for a table of draft to new task ID, or the reason a draft was dropped, and not to edit this repo. Once the developer supplies that table, finish the delivery here as the task-tracker skill says (Work for another repo, Delivering a draft): replace every reference to a delivered draft with the new task forge path, and delete the draft. AD-23 names one of the drafts in external_blockers.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 No draft that the table lists as delivered or dropped is left in backlog/outbox/copier-python/, and nothing refers to one
- [ ] #2 mise run tasks -- check passes
<!-- AC:END -->
