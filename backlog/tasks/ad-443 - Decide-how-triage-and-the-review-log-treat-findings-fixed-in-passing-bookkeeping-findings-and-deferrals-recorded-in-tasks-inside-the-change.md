---
id: AD-443
title: >-
  Decide how triage and the review log treat findings fixed in passing,
  bookkeeping findings and deferrals recorded in tasks inside the change
status: To Do
assignee: []
created_date: '2026-12-06T21:27:35Z'
updated_date: '2026-12-31T00:16:41Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
references:
  - docs/review-log/README.md
  - docs/decisions/review-wave-stopping.md
priority: low
type: decision
ordinal: 89000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f08d104a-880d-4bae-a43f-629c98f2b352
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Triage in the AD-327 LLD slice met three cases the review-wave rules don't settle. First, docs/review-log/README.md line 18 says the Accepted, Deferred and Rejected cells record triage's rulings, while line 19 says a finding fixed by an edit the change makes is Accepted; findings the author fixed in passing were counted both ways. Second, a bookkeeping finding (a wrong review-log cell) or a near-free wording fix in a passage an accepted fix already edits fits none of fix now, backlog task or not worth it. Third, a deferral recorded by editing a task file that is part of the change edits the artifact: it is unclear whether it needs a wave.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 the review-log README states one rule for counting a finding fixed in passing
- [ ] #2 the review-wave decision or AGENTS.md says how triage rules on bookkeeping findings, ride-along fixes and deferrals recorded in tasks inside the change
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-486 moved the rules this task's criteria name: triage's rulings are in skills/delivery-loop/references/review-loop.md (The rulings) and the rules for a wave's review-log row in skills/delivery-loop/references/review-log.md. A ruling here changes those files (or the review-wave decision), not AGENTS.md or docs/review-log/README.md, which keeps only this repo's probe, eval and scenario rows.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 74fedf90-fc50-4ed3-b207-4e56020ec31c
created: 2026-12-31T00:16:41Z

---

Two more cases, from AD-580 (2026-12-30). The definition of deferred allows a note only on a task the change already edits, but three of four deferrals fitted best as notes on tasks it did not edit. And nothing says how to count a fork whose recommended reading changes nothing: it was counted as both a fork and rejected.

---
<!-- COMMENTS:END -->
