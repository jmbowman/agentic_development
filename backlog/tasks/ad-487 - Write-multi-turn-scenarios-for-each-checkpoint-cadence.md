---
id: AD-487
title: Write multi-turn scenarios for each checkpoint cadence
status: To Do
assignee: []
created_date: '2026-12-10T13:11:45Z'
updated_date: '2026-12-11T12:43:40Z'
labels: []
milestone: m-5
dependencies:
  - AD-486
  - AD-136
references:
  - docs/decisions/process-component.md
  - docs/decisions/checkpoint-cadence.md#other-repos
priority: medium
type: eval
ordinal: 108000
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
docs/decisions/process-component.md (Question 2) has the `delivery-loop` core hold four checkpoint cadences, each applying where the developer names it in an instruction file the agent loads (the repo's own or their user-level file) or asks the session for it: every phase, three checkpoints, and the experiments delivery only and none. Single-prompt evals can't check a cadence, since it is about where a session stops across a whole slice. Write interactive scenarios (pytest-claude-code-evals, under `evals/delivery-loop/interactive/`) for each cadence the template offers: the session stops where the slice's cadence says and nowhere else, goes on between stops, logs each default it takes, still stops at once for a hard-to-undo action or a question with no defensible default, and, under "none", rules patch on a loop's first escalation and stops at a second.

**Why it matters:** AD-403 and the ruling on the experimental cadences judge the cadences from these scenarios as well as the review log.

**Why an agent:** scenario writing against the shipped skill
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each cadence the template offers has scenarios for stopping where it says, going on between stops and logging defaults
- [ ] #2 The escalation rule under none has a scenario
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
DLV-LOOP-CAD-025 (docs/intent/delivery-process/delivery-loop/delivery-loop-specs.md) is the deferred spec these scenarios verify, for every cadence, every phase included; read its exceptions there.
<!-- SECTION:NOTES:END -->
