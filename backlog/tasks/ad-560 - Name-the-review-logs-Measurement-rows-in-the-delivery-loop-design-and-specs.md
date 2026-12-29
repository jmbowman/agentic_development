---
id: AD-560
title: Name the review log's Measurement rows in the delivery-loop design and specs
status: To Do
assignee: []
created_date: '2026-12-25T08:09:09Z'
updated_date: '2026-12-25T12:40:17Z'
labels: []
milestone: m-6
dependencies: []
references:
  - AD-533
  - DLV-LOOP-REPO-004
  - DLV-LOOP-REF-013
priority: low
type: docs
ordinal: 145000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
    role: created
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/review-log/README.md gives the rules for four kinds of row that are this repo's own: Probe, Evals, Interactive and Measurement, the last added with AD-533 for a trial that measures what a step achieves on real inputs, outside the eval runner. The delivery-loop leaf owns the split between that README and the skill's review-log reference (DLV-LOOP-REPO-004, DLV-LOOP-REF-013), and still names three kinds. Its design says "probe, eval and scenario" in The step references, in This repo's own rules and in the Decisions row "The review log's rules" ("Those three kinds"); both specs list the three; their tests look for the three phases; and the delivery-process sub-HLD's Ledger records says the same. A session isn't misled, since it reads the README when it adds a row. But a check of the README against the design finds Measurement rules with no design behind them, and DLV-LOOP-REF-013 and its test wouldn't catch a Measurement rule added to the skill's review-log reference. Found by the edge-case probe on the delivery-loop design during AD-556, which left those passages alone.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The delivery-loop design names measurement rows wherever it lists this repo's own kinds of review-log row, and the delivery-process sub-HLD's Ledger records agrees with it
- [ ] #2 DLV-LOOP-REPO-004 and DLV-LOOP-REF-013 cover measurement rows, and their tests fail when the README lacks the Measurement rules or the skill's review-log reference gains one
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
created: 2026-12-25T12:40:17Z

---

Also for this task's slice, since it edits the same test file. In tests/test_delivery_loop_skill.py, `STATED["DLV-LOOP-REF-019"]` has one term, ``r"`lidc specs [^`]*--json`"``, for the two forms of `lidc specs` that the spec names ("under an ID prefix or with given IDs"), so the test passes when skills/delivery-loop/references/briefs.md loses either form. Replace that term with two, ``r"`lidc specs --prefix [^`]*--json`"`` and ``r"`lidc specs <ID>[^`]*--json`"``. Against briefs.md as it stood on 2026-12-25 both match, and with either form deleted the test fails on that form's term. No spec or design passage changes. Wave 2 of AD-556's review loop found this (W2-A1) and deferred it, because the lookup still works with either form missing (AD-556).

---
<!-- COMMENTS:END -->
