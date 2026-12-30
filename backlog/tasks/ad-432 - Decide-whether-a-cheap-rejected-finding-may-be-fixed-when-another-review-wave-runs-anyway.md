---
id: AD-432
title: >-
  Decide whether a cheap rejected finding may be fixed when another review wave
  runs anyway
status: To Do
assignee: []
created_date: '2026-12-06T00:44:52Z'
updated_date: '2026-12-30T00:22:32Z'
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

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-486 moved AGENTS.md's Review waves rule into skills/delivery-loop/references/review-loop.md, where the triage bar and the ruling definitions now sit (The rulings); a ruling here changes that file.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: ab0479fc-3bbf-43b2-bbc5-3fb2097448e8
created: 2026-12-09T01:03:01Z

---

AD-253 wave 1 rejected two known-false figures on a public wiki page ("three" links where there are two, "7 ms" where the arithmetic gives 8), both cheap to fix, in a wave whose accepted findings made another wave certain. They stayed wrong until the developer had them fixed directly after the loop.

---

author: f80bed8e-2f54-48ef-93c5-4a29ac4d5c23
created: 2026-12-10T12:58:15Z

---

AD-350 wave 1 (2026-12-09) again rejected cheap fixes on public wiki pages (a line anchor three lines off, an overstatement repeated in three places) in a wave whose accepted findings made another wave certain; the triage agent noted the rule gives no path for them.

---

author: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
created: 2026-12-29T19:11:17Z

---

Two more cases from AD-554: with the developer present at delivery, a wave's single small finding went to them in place of a triage agent and a further wave, twice. A triage agent also noted that the rulings give no outcome for a true one-sentence fix that isn't worth a wave.

---

author: claude-code 45004644-dea7-446b-aef6-ab7f3231680d
created: 2026-12-30T00:22:32Z

---

Two more cases (2026-12-25 and 29): the only finding of a wave was one false sentence, in a draft commit message (AD-548) and in a task comment (AD-551). The author fixed each without triage or another wave, and the review log says so.

---
<!-- COMMENTS:END -->
