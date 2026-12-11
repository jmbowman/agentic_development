---
id: AD-487
title: Write multi-turn scenarios for each checkpoint cadence
status: To Do
assignee: []
created_date: '2026-12-10T13:11:45Z'
labels: []
milestone: m-5
dependencies:
  - AD-486
  - AD-136
priority: medium
type: eval
ordinal: 108000
references:
  - docs/decisions/process-component.md
  - docs/decisions/checkpoint-cadence.md#other-repos
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 55762320-b9ff-4b7d-9688-1e4c795eda1a
    role: created
    date: '2026-12-10'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/process-component.md (Question 2) has the `delivery-loop` core hold four checkpoint cadences, each applying where the repo records its developer's choice: every phase, three checkpoints, and the experiments delivery only and none. Single-prompt evals can't check a cadence, since it is about where a session stops across a whole slice. Write interactive scenarios (pytest-claude-code-evals, under `evals/delivery-loop/interactive/`) for each cadence the template offers: the session stops where the repo's cadence says and nowhere else, goes on between stops, logs each default it takes, still stops at once for a hard-to-undo action or a question with no defensible default, and, under "none", rules patch on a loop's first escalation and stops at a second.

**Why it matters:** AD-403 and the ruling on the experimental cadences judge the cadences from these scenarios as well as the review log.

**Why an agent:** scenario writing against the shipped skill
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each cadence the template offers has scenarios for stopping where it says, going on between stops and logging defaults
- [ ] #2 The escalation rule under none has a scenario
<!-- AC:END -->
