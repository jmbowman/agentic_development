---
id: AD-246
title: Obtain unread research papers behind the review-burden note
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-24T05:49:07Z'
labels:
  - prior-art
milestone: m-7
dependencies: []
references:
  - >-
    docs/prior-art/2026-10-27-review-and-comprehension-burden.md#Limitations
    checked in source
priority: low
type: chore
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The note read most papers as abstracts only. Lawfully obtain (open access, author or institutional copy) and drop into inbox/ the ones it flags: Inozemtseva & Holmes 2014, Shi et al. 2014, Scanniello et al. 2014 (read in full or statistics sections only), and the 2026 preprints Kaufman et al. (arXiv 2607.08885), Banik et al. (2606.18168), Hill (ESEM 2026), Belhouchette et al. (2607.20189). Not found at all: Rong et al. on checklist training, Kemerer & Paulk on review rate. The note has no 'worth retrieving manually' list, so this is drawn from its could-not-verify section. Done when files are in inbox/ and the note's read state is updated.

**Why it matters:** Raises evidence behind claims the note currently caps at abstract level.

**Why the developer:** Obtaining papers by lawful means is a human action
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-21: Kemerer and Paulk 2009 is now in the main checkout's inbox/code_review/PSP_Data.pdf (the author's copy, sites.pitt.edu/~ckemerer), supplied for AD-530; the review-burden note can be updated from it.

2026-12-24: The AD-533 trial found one more author copy a script can download: Shi et al. 2014, https://users.ece.utexas.edu/~gligoric/papers/ShiETAL14EvolRed.pdf. It found no copy of Inozemtseva and Holmes 2014 (10.1145/2568225.2568271), of Scanniello et al. 2014 (10.1145/2601248.2601259; the Chalmers record links a file that is gone), or of Rong et al. 2012, "The Effect of Checklist in Code Review for Inexperienced Students" (10.1109/CSEET.2012.22), and it could not identify the Hill paper. The three 2026 preprints with arXiv numbers need no developer step: an agent can read them on arXiv.
<!-- SECTION:NOTES:END -->
