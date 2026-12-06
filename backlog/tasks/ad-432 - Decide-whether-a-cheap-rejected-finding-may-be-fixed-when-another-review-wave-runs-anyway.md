---
id: AD-432
title: >-
  Decide whether a cheap rejected finding may be fixed when another review wave
  runs anyway
status: To Do
assignee: []
created_date: '2026-12-06T00:44:52Z'
labels:
  - loose-end
milestone: m-7
dependencies: []
references:
  - docs/decisions/review-wave-stopping.md
priority: low
type: decision
ordinal: 91000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 304e2af8-69e1-4b52-8443-a9128726558d
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The review-wave decision says findings triage rejects are not applied in the loop, and has triage accept a finding only when it is worth another wave on its own. In the prior-art-search slice for AD-46 and AD-47, two triage agents noted that once one finding is accepted a wave follows anyway, so a rejected finding in the same file costs almost nothing to fix, and one listed such fixes as fold-ins. The session left them unapplied, as the decision says, and four small grader and prompt weaknesses shipped knowingly. Decide whether triage may name rejected findings to fix alongside an accepted one, and if so how the review log counts them.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The review-wave decision doc says whether a rejected finding may be fixed alongside an accepted one, and the Review waves rule in the instruction file agrees with it.
<!-- AC:END -->
