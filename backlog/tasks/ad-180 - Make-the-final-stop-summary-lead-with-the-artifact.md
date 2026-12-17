---
id: AD-180
title: Make the final stop summary lead with the artifact
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-17T16:41:23Z'
labels:
  - prior-art
milestone: m-6
dependencies:
  - AD-369
  - AD-372
  - AD-486
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#4. Spec
    and plan review
priority: medium
type: docs
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Per AD-369's ruling: once a review loop has stopped, the stop summary leads with the artifact (what changed and where to read it) and puts the per-wave findings after it as a record, so the findings do not frame the developer's one read of the finished artifact. During the loop, questions lead with the finding and only the context needed to answer it. AD-199 writes this into this repo's AGENTS.md as an interim rule; AD-486, the `delivery-loop` skill's first slice, carries it into the shipped text, and this task closes with it. Evidence: a crossover study found students who started with an assistant improved about half as much.

**Why it matters:** Protects the developer's independent read of each finished artifact.

**Why an agent:** guidance text, written in AD-486's slice
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-372 ruled (docs/decisions/process-component.md) that the shipped process guidance is the `delivery-loop` skill. This task is folded into its first slice, AD-486, which brings the stop-summary rule into the shipped text; close this task with it.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Closed with AD-486: the rule that a stop held after a review loop leads with the artifact (what changed and where to read it), with the per-wave findings after it as a record, and that questions during a loop lead with the finding, ships in the delivery-loop skill's references/stops.md (What a stop presents).
<!-- SECTION:FINAL_SUMMARY:END -->
