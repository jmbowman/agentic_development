---
id: AD-214
title: Design the review orchestrator's document mode for spec review around LID's design phases
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-10T13:12:43Z'
labels:
  - open-question
milestone: m-6
dependencies:
  - AD-140
  - AD-369
  - AD-372
  - AD-483
  - AD-175
  - AD-178
references:
  - docs/decisions/process-component.md
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#4. Spec
    and plan review
  - docs/decisions/review-wave-stopping.md
  - docs/intent/lld-probes/lld-probes-design.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/process-component.md (Question 1) makes the spec review around LID's design phases the document mode of the review-orchestration leaf under the `delivery-process` sub-HLD, not a component of its own: the checkpoint cadence already runs one review loop over the HLD, LLD and specs together, and the synthesis plans spec review as part of the orchestrator. Design that mode in the review-orchestration leaf's LLD and specs through LID, starting from the synthesis note's 'Spec and plan review' stage, on the lenses (AD-175) and the dispatch plan (AD-178) it builds on. Its review waves follow docs/decisions/review-wave-stopping.md; the design doesn't define its own stop rule. Done when the review-orchestration LLD specifies the document mode and the sub-HLD links it.

Input from AD-5's edge audit (2026-11-20), as the probe subagents reported it: a word cap and a target number of findings pulled against each other in four briefs, so findings were merged and lost detail; blind readers kept drawing on outside knowledge (the language's libraries, the adopted tool's conventions) and asked for the likely sources to be named in the brief; and the spec file's definitions produced cross-spec forks that per-line readers missed, which a cross-spec reader caught.

**Why it matters:** Catches spec defects before they cascade to tests and code.

**Why an agent:** agent drafts under LID; developer reviews at the stops
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code
created: 2026-12-03T05:22:37Z

---

AD-179 designed part of this ground: the Phase 2 edge-case probe, the decision-coverage check, where each runs in a walk, and the step where the session rules on their findings are in `docs/intent/lld-probes/lld-probes-design.md`. The spec-review loop builds around them and need not design them again.

---
<!-- COMMENTS:END -->
