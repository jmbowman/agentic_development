---
id: AD-197
title: Start a practice ledger recording what each process stage's data says
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-25T07:57:41Z'
labels:
  - prior-art
milestone: m-6
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#15.
    Evaluating the process itself
  - docs/wiki/pre-registered-trials.md
priority: medium
type: docs
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Adopt agentops' practice ledger as a method: label each practice held, changed shape, did not survive or still testing, with the evidence class of each row (S, s, D, P, X, R, dev), covering the 15 stages. Seed it from the synthesis and docs/review-log/ and update after each measured trial. Done when a ledger file exists in docs/ and the review log or wrap-up points to it.

**Why it matters:** Records what the repo's own data says about each stage.

**Why an agent:** doc authoring
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Each pre-registered trial file in docs/trials/ ends with an Outcome section that holds one of the ledger's four labels (held, changed shape, did not survive, still testing) and what the result shows in plain words, as docs/wiki/pre-registered-trials.md says under Reporting (AD-167). The ledger can collect those lines; until it exists, the trial file is the record of the outcome.

A procedure tried by adoption on real slices (the test-first decision's, for one) has no file in docs/trials/: the ledger takes its outcome from where its ruling is recorded.
<!-- SECTION:NOTES:END -->
