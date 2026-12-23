---
id: AD-410
title: >-
  Decide how a review-log row counts a finding fixed by a record edit that needs
  no wave
status: To Do
assignee: []
created_date: '2026-12-04T03:27:49Z'
updated_date: '2026-12-23T22:13:46Z'
labels:
  - loose-end
milestone: m-7
dependencies: []
references:
  - docs/review-log/README.md
priority: low
type: decision
ordinal: 80000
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
The review-log README says a finding fixed by an edit the change itself makes, "a new or edited task included", is *Accepted*, "since the next wave reviews that edit". Review waves step 4 says an edit that only records a ruling needs no wave of its own. In AD-179's delivery loop, triage ruled several findings as corrections to a task comment, a task description or a review-log count, with no wave, and their rows counted them under *Rejected* and said so in *Lenses* (`docs/review-log/2026-12-03-lld-probes.md`, Code waves 3 and 5). One triage counted them as accepted and split the tally in words. The two rules give different counts for the same wave, and a triage brief has no named outcome for such a finding.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The review-log README and the Review waves rule say how a finding fixed by a record edit that needs no wave is ruled and counted
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-486 moved the review-log row rules for waves out of AGENTS.md and the review log README into skills/delivery-loop/references/review-log.md (A wave's row), and the review-wave procedure into references/review-loop.md; a ruling here changes those files.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 5d4c3158-f113-46f4-8b12-5101015f6f21
created: 2026-12-23T22:13:46Z

---

Recurred in AD-88's review loop, wave 7 (W2, docs/review-log/2026-12-22-prior-art-repo-enrichment.md): a verified finding that a review-log row sat in the wrong dated file. Triage rejected it as a wave finding, since review-log rows record what was reviewed, while noting the README's naming rule still bound the author; the rows were moved without a wave. The triage brief had no named outcome for a verified finding whose fix is a record edit, so triage wrote "rejected, but do it anyway".

---
<!-- COMMENTS:END -->
