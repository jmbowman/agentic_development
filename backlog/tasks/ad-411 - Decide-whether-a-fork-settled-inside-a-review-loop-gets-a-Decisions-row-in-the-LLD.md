---
id: AD-411
title: >-
  Decide whether a fork settled inside a review loop gets a Decisions row in the
  LLD
status: To Do
assignee: []
created_date: '2026-12-04T03:27:51Z'
updated_date: '2026-12-16T03:35:54Z'
labels:
  - inference
milestone: m-6
dependencies: []
references:
  - docs/intent/lld-probes/lld-probes-design.md
priority: low
type: decision
ordinal: 81000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 8cbde005-7c86-4e35-bfeb-6f6fc0fb2623
    role: created
    date: '2026-12-03'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
An unchecked conclusion from AD-179's review loops, for the developer to rule on before anyone acts on it. When triage settles a fork and its reading is taken, the choice is logged in the slice's decision log, which is gitignored scratch. In AD-179 two such forks (which files the edge-case reader may open; which rulings reach the decision log) had no row in the LLD's Decisions & Alternatives table, and a later cold-read reviewer reported both as choices a reader couldn't find. Triage rejected those findings because the LLD's body gave each reason. The inference is that a fork whose reading changes the design should get a Decisions row as part of its fix, so the tracked design carries the alternatives once the scratch log is gone.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The Review waves or Checkpoints rule says whether a settled fork's fix includes a Decisions row, or the question is closed with a reason
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-486 moved AGENTS.md's Review waves and Checkpoints rules into the delivery-loop skill: forks in references/review-loop.md (The rulings) and rules/cadence.md, the decision log in references/stops.md; a ruling here changes those files.
<!-- SECTION:NOTES:END -->
