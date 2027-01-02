---
id: AD-589
title: >-
  State in delivery-loop's review-log reference that a fork kept without an edit
  counts as Rejected
status: To Do
assignee: []
created_date: '2027-01-02T00:04:04Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
priority: medium
priority_set_by: agent
type: chore
performer: agent
agent_tier: fast
effort: S
sessions:
  - agent: claude-code
    id: 31e70ce8-b2e2-446c-837e-a23f48c40d1a
    role: created
    date: '2027-01-01'
ordinal: 168000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
skills/delivery-loop/references/review-log.md (A wave's row) says a fork counts under the reading triage recommends, which is Accepted when that reading changes the artifact. It doesn't say where a fork goes when its recommended reading changes nothing. In the 2027-01-01 supplied-papers slice, wave 1's triage counted such a fork in no ruling column, so the review-log row's Accepted, Deferred and Rejected summed to 10 against 11 found; a later wave caught it.

**Why an agent:** a one-sentence rule and a triage check, with the case at hand (docs/review-log/2027-01-01-supplied-papers.md).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 review-log.md says a fork whose recommended reading changes nothing counts as Rejected
- [ ] #2 The triage guidance (review-loop.md's triage lessons or the triage brief in briefs.md) asks triage to check that Accepted, Deferred and Rejected add up to Found before writing its counts
<!-- AC:END -->
