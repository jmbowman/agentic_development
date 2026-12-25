---
id: AD-246
title: Obtain unread research papers behind the review-burden note
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-25T06:36:32Z'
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
sessions:
  - agent: claude-code
    id: 3b1dcbb5-09b6-4bbe-8a5b-c54138704a5e
    role: worked
    date: '2026-12-25'
  - agent: claude-code
    id: 3b1dcbb5-09b6-4bbe-8a5b-c54138704a5e
    role: finished
    date: '2026-12-25'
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

2026-12-25: read from legal copies: Kaufman et al., Banik et al. and Belhouchette et al. (arXiv); Hill, identified as "Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects" (10.4230/LIPIcs.ESEM.2026.84, open access); Inozemtseva and Holmes (www.cs.ubc.ca/~rtholmes) and Shi et al. (users.ece.utexas.edu/~gligoric), author copies; Scanniello et al. as the authors' 2013 technical report on the same experiments (www.cse.chalmers.se/~burden); Kemerer and Paulk from inbox/code_review/. Rong et al. 2012 stays abstract only, with no legal free copy found; the verdict does not rest on it.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Every paper the task names has been read from a legal copy except Rong et al. 2012, which is recorded as abstract only. The PDFs were not added to inbox/: the note links a public copy of each one read. The review-burden note now gives their read states and links, and the claims the full texts narrowed are corrected: which explanations hurt accuracy (Kaufman), the median and not only the worst-case loss from test reduction (Shi), how far coverage correlates with effectiveness (Inozemtseva and Holmes), that a time cost of diagrams is not ruled out (Scanniello), that the delay of chained changes depends on the ecosystem (Belhouchette), and how little Hill says about real specs. No adopt or reject verdict changed. Restatements elsewhere were corrected too: what the diagram experiments found, in the repo-maps note and a copier-python outbox draft; the effect of explanations, in AD-242; and the link between strong assertions and merging (Banik), in the success-stories note and its README. Checked by a review loop against the papers' text.
<!-- SECTION:FINAL_SUMMARY:END -->
