---
id: AD-462
title: >-
  Settle forge paths with nested namespaces and backlogs outside a git
  repository
status: To Do
assignee: []
created_date: '2026-12-08T23:38:46Z'
updated_date: '2026-12-09T00:11:59Z'
labels:
  - loose-end
dependencies: []
priority: low
type: feature
ordinal: 100000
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
The LLD edge-case probe of 2026-12-08 on the task-tracker LLD (tmp review record edge-case-5, findings 1 and 17) found two gaps in Layout that predate AD-336. (1) A forge path is defined as <host>/<owner>/<repo>, so an origin in a nested namespace such as a GitLab subgroup (gitlab.com/group/sub/repo) has no defined normalization: the repo may read its own references as another repo's, or the reference forms, a draft's target and the repos settings may reject it. (2) --root may name a directory that is in no git repository, and the forge path, the references ignore check, the ledger and the blocker back ends' working directory all need the repo; the listed errors don't cover it. Why it matters: a consumer on GitLab with subgroups, or a backlog kept outside git, hits undefined behaviour. Why an agent: an LLD and spec change with the cases named.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The task-tracker LLD and specs say how a forge path with more than three parts is normalized and compared
- [ ] #2 The task-tracker LLD and specs say what the task tool does when the backlog directory is in no git repository
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-406's unhandled paths 2 and 3 are this task's items (2) and (1): rule them here, and mark them ruled in AD-406.
<!-- SECTION:NOTES:END -->
