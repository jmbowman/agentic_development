---
id: AD-517
title: Adapt the session wrap-up to a developer who reviews its edits in a diff
status: To Do
assignee: []
created_date: '2026-12-17T05:12:19Z'
labels: []
milestone: m-4
dependencies: []
priority: medium
type: feature
ordinal: 125000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 512ecee3-2455-4dfa-bddf-f12bf30485b7
    role: created
    date: '2026-12-17'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The wrap-up was built for a developer who confirms every word in the chat. The developer now reviews and stages changes in a diff viewer (Orca's, or git in a terminal), works in linked worktrees that are deleted once merged, and has agents draft commit-message.md. Four changes adapt the skill to that workflow, and they touch the same steps (6 to 11) and safety rules, so they go through one slice and one review loop: the subtasks below, AD-408 (keep what a worktree's tmp/ holds) and AD-468 (route lessons about shipped rule files to their skill).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Every subtask, AD-408 and AD-468 included, is Done
<!-- AC:END -->
