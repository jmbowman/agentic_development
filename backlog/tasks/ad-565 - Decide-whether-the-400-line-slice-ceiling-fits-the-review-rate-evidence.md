---
id: AD-565
title: Decide whether the 400-line slice ceiling fits the review-rate evidence
status: To Do
assignee: []
created_date: '2026-12-25T14:20:16Z'
labels:
  - loose-end
milestone: m-7
dependencies: []
references:
  - AD-246
  - docs/prior-art/2026-10-27-review-and-comprehension-burden.md
priority: low
type: decision
ordinal: 146000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 3b1dcbb5-09b6-4bbe-8a5b-c54138704a5e
    role: created
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The review-burden note (docs/prior-art/2026-10-27-review-and-comprehension-burden.md) starts from a ceiling of about 400 changed lines per slice, taken from an earlier search. AD-246 added Kemerer and Paulk 2009 to it: code reviews at 200 lines an hour or less found 56-57% of defects, against 45-47% for faster ones. At that rate 400 lines take two hours, longer than the 60 to 90 minutes after which the same note says defect finding drops (Dunsmore 2000, from a secondary source).

The rate may not carry over: the reviewers were developers checking their own small programs (a median of about 120 lines) with a checklist, and the authors recommend calibrating it locally.

Options: keep the ceiling; lower it to what one sitting covers (about 200 to 300 lines); or keep it and suggest splitting a large review into sittings.

**Why it matters:** the ceiling shapes how work is cut into slices, and so how carefully each one is read.

**Why the developer:** it trades their reading time against the number of slices
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The ruling is recorded in the review-burden note, with its reason
<!-- AC:END -->
