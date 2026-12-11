---
id: AD-489
title: Rule whether the LLD probes ship in the delivery-loop skill
status: To Do
assignee: []
created_date: '2026-12-10T13:11:58Z'
labels: []
milestone: m-6
dependencies: []
priority: low
type: decision
ordinal: 110000
references:
  - docs/intent/lld-probes/lld-probes-design.md
  - docs/decisions/process-component.md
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
The LLD probes (docs/intent/lld-probes/lld-probes-design.md) run on trial in this repo and are not shipped. docs/decisions/process-component.md (Question 1) rules that they ship once their trial shows they work well: their prompts and the rule that runs them then move into the `delivery-loop` skill, by their own decision. Once enough probe runs have Probe rows in docs/review-log/, read those rows (findings accepted against rejected, what the later review waves found that the probes missed, cost) and rule whether each probe ships, changes, or is dropped. A kept probe moves into the skill in a task created with the ruling.

**Why it matters:** no task judges the probes' trial, so they would stay this repo's rule indefinitely.

**Why the developer:** keeping or dropping a trial is the developer's ruling
<!-- SECTION:DESCRIPTION:END -->
