---
id: AD-465
title: Weigh sharing the blocker lookup cache across a repo's worktrees
status: To Do
assignee: []
created_date: '2026-12-09T00:12:12Z'
labels:
  - loose-end
dependencies: []
priority: low
type: feature
ordinal: 103000
performer: agent
agent_tier: strong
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
The task-tracker LLD (AD-336) keeps the blocker lookup cache in .cache/ in the backlog directory, so each worktree has its own. Where every session runs in a new worktree and a tracker is reachable only through an agent's MCP server, each worktree's agent reads the same items again before its tasks become ready, and a back end's answers are fetched again per worktree. Found by review wave 1 of AD-336 (finding F5). Weigh a cache in the git common directory, which every worktree sees, falling back to the working tree where a sandbox can't write there; if declined, give the cost in the LLD's Cache location row. Why it matters: repeated reads cost each session time and tracker calls. Why an agent: a design question with the options named.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The task-tracker LLD says where the blocker cache lives for a repo with several worktrees, and why
<!-- AC:END -->
