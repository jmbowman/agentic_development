---
id: AD-582
title: >-
  Decide whether the HLD Versioning rules allow a major change in a minor
  release before 1.0
status: To Do
assignee: []
created_date: '2026-12-31T00:16:36Z'
labels:
  - loose-end
milestone: m-2
dependencies: []
references:
  - docs/high-level-design.md
  - docs/intent/task-tracker/task-tracker-design.md
  - AD-22
priority: low
type: decision
ordinal: 161000
performer: human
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
The task-tracker LLD says that before this repo reaches 1.0, a release that would be a major version under the HLD versioning rule may ship as a minor one. The Versioning paragraph of the HLD (System Design) says no such thing, so its text can be read as calling for 1.0.0 at the first change consumers must react to. v0.4.0 did not need the allowance: its one preset change asked nothing of consumers. The question came up while its version was reviewed. Decide whether the allowance holds for every component, and state it in the HLD, or drop it from the LLD.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The HLD Versioning paragraph and the task-tracker LLD agree on what a release before 1.0 may contain
<!-- AC:END -->
