---
id: AD-488
title: >-
  Rule whether the experimental checkpoint cadences are offered beyond
  greenfield repos
status: To Do
assignee: []
created_date: '2026-12-10T13:11:57Z'
labels: []
milestone: m-6
dependencies:
  - AD-487
priority: low
type: decision
ordinal: 109000
references:
  - docs/decisions/checkpoint-cadence.md#other-repos
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 55762320-b9ff-4b7d-9688-1e4c795eda1a
    role: created
    date: '2026-12-10'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/process-component.md (Question 2) and docs/decisions/checkpoint-cadence.md (Other repos) offer two experimental cadences, delivery only and none, to greenfield repos where the aim is to see how fast and how well agents build with this process; repos that matter more keep a cadence with checkpoints until the experiments' records say otherwise. Each delivery's Checkpoint row in the review log names its cadence. Once greenfield repos have run either experiment on enough slices, read their Checkpoint rows and the multi-turn cadence scenarios' results and rule, for each experiment, whether it is offered beyond greenfield repos, kept as an experiment, or dropped.

**Why it matters:** the experiments trade the developer's rulings on intent for speed, and only their records can say whether that trade holds.

**Why the developer:** it governs how much of the developer's review a repo gives up
<!-- SECTION:DESCRIPTION:END -->
