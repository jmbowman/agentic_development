---
id: AD-530
title: Obtain unread papers behind the human-review prior-art note
status: Done
assignee: []
created_date: '2026-12-19T05:38:03Z'
updated_date: '2026-12-21T16:25:38Z'
labels:
  - prior-art
milestone: m-7
dependencies: []
references:
  - >-
    docs/prior-art/2026-12-19-human-review-across-the-process.md#Worth
    retrieving manually
priority: medium
type: chore
ordinal: 134000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 1d8d2a34-b725-484d-8130-ff5f883ed650
    role: created
    date: '2026-12-19'
  - agent: claude-code
    id: 1d8d2a34-b725-484d-8130-ff5f883ed650
    role: finished
    date: '2026-12-21'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The note docs/prior-art/2026-12-19-human-review-across-the-process.md read several decisive papers as abstracts only, or not at all, and lists them under Worth retrieving manually: risk assessment analytics in code review (EMSE 2024, 10.1007/s10664-024-10443-x), Kemerer and Paulk 2009 (10.1109/TSE.2009.27), McIntosh et al. 2014 (10.1145/2597073.2597076), Fregnan et al. 2022 (10.1145/3540250.3549177), Braz et al. 2022 (10.1145/3510003.3511560), and Duggan and Payne 2009 (10.1037/a0016995). Their results bear on how reading is calibrated (R4) and where scrutiny goes (R5). Kemerer and Paulk is also on AD-246's list: one copy in inbox/ serves both, and the session that reads it updates both notes.

**Why the developer:** obtaining papers by lawful means is a human action.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each listed paper is in the main checkout's inbox/, or recorded as unobtainable
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-21: the developer supplied McIntosh et al. 2014, Fregnan et al. 2022 and Braz et al. 2022 (inbox/code_review/); read and folded into the note's verdict point 5 and papers table, and removed from Worth retrieving manually. Still to obtain: the 2024 risk-assessment analytics paper, Kemerer and Paulk 2009, Duggan and Payne 2009.

2026-12-21: the developer supplied Duggan and Payne 2009 (the University of Bath author manuscript); read in full and folded into the note's verdict point 3 and papers table. Still to obtain: the 2024 risk-assessment analytics paper and Kemerer and Paulk 2009.

2026-12-21: the developer supplied the last two, Yu et al. 2024 (rebels.cs.uwaterloo.ca) and Kemerer and Paulk 2009 (sites.pitt.edu), both author-hosted copies found by title search; read in part and folded into the note's verdict points 1 and 5 and papers table. Worth retrieving manually is now empty.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All six listed papers were supplied by the developer into the main checkout's inbox/code_review/ and read: McIntosh et al. 2014, Fregnan et al. 2022, Braz et al. 2022, Duggan and Payne 2009, Yu et al. 2024, Kemerer and Paulk 2009. The note docs/prior-art/2026-12-19-human-review-across-the-process.md was updated for each (verdict points 1, 3 and 5, papers table), each batch cleared a review wave, and its Worth retrieving manually list is empty. Kemerer and Paulk was also on AD-246's list; the review-burden note was not updated here, as the description planned: AD-246 has a note that the copy is in inbox/code_review/ and that the note can be updated from it. Finding author-hosted copies by title search is AD-533.
<!-- SECTION:FINAL_SUMMARY:END -->
