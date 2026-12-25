---
id: AD-247
title: Obtain unread papers behind the change-presentation note
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-25T05:07:30Z'
labels:
  - prior-art
milestone: m-7
dependencies: []
references:
  - >-
    docs/prior-art/2026-10-30-change-presentation.md#Limitations checked in
    source
priority: low
type: chore
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Still abstract-only or unavailable in the note: Alcocer et al. (IEEE blocked the download), Feigenspan, LSDiff, SemaDiff, ReviewFactor, RefactoringMiner's PurityChecker, the TU Delft theses, and Robbes & Lanza 2006 (a FASE 2007 paper stands in). Several 2026 preprints (CG-Diff, D-Diff, Kaufman arXiv 2607.24601) are unreviewed. Lawfully obtain what is worth reading and drop it in inbox/. The note has no 'worth retrieving manually' list; this comes from its could-not-verify section. Done when files are supplied and the note's read states updated.

**Why it matters:** Firms up the evidence for the diff-presentation design.

**Why the developer:** Obtaining papers by lawful means is a human action
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-11: The developer supplied Alcocer et al. (IEEE Access 2023). It was read in full, and the note was updated. Nothing was significant and no test is named; the non-significant trends lean to unified view. It moved to the note's read-in-full list. The rest of the list stays as the description gives it.

2026-12-24: The AD-533 trial found copies a script can download of Feigenspan et al. 2013 (https://www.cs.cmu.edu/~ckaestne/pdf/ese12.pdf), LSDiff (Kim and Notkin 2009, http://web.cs.ucla.edu/~miryung/Publications/icse09-lsdiff.pdf) and the PurityChecker thesis (Nouri, Concordia, https://spectrum.library.concordia.ca/id/eprint/993129/1/Nouri_MA_S2024.pdf). SemaDiff (arXiv 2607.13111) and D-Diff (arXiv 2608.22207) are on arXiv. An agent can read all of these. Robbes and Lanza 2006 is open access, but the publisher refuses scripts: open https://www.sciencedirect.com/science/article/pii/S1571066106005317/pdf in a browser. No copy was found of the ReviewFactor paper (Ge et al. 2017, "Refactoring-aware code review", 10.1109/VLHCC.2017.8103453). The TU Delft theses were not tried, since the note gives no titles.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code 5d9e0a83-28f1-4b14-8c64-73f40c02fd09
created: 2026-12-25T05:07:30Z

---

Robbes and Lanza 2006 also has an open-access record in an author's university repository: https://bia.unibz.it/esploro/outputs/journalArticle/A-Change-based-Approach-to-Software-Evolution/991005773735801241. Its PDF link redirects to a storage host. The AD-533 trial stopped there, but the skill's final rule allows the download, which hasn't been tried. The page needs a fetch tool that runs JavaScript.

---
<!-- COMMENTS:END -->
