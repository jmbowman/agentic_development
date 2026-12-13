---
id: AD-500
title: >-
  Tell supplied-paper readers that text extraction drops tables and figure
  values
status: To Do
assignee: []
created_date: '2026-12-13T12:52:29Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - AD-279
  - docs/review-log/2026-12-11-prior-art-supplied-papers.md
priority: low
type: chore
ordinal: 112000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 1e76aed8-5314-4f7f-824c-84244b320ffe
    role: created
    date: '2026-12-13'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Reading six supplied papers in full (AD-279 and related tasks) showed two traps the prior-art-search skill's guidance on a supplied paper doesn't mention.
- pdftotext -layout dropped every value in the tables and image-only figures of three of the papers (Palantír, Alcocer et al., Ahmeti et al.). The readers got the numbers only by viewing the PDF pages as images.
- A figure in an abstract can be missing from the body: Santana et al.'s 63% appears only in the abstract, which only a full-text grep showed.

A reader that trusts the extraction, or checks only the Results section, can report a figure it never verified. Add both points to the skill's guidance for reading a supplied paper, through the repo's review loop.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The prior-art-search skill's guidance on reading a supplied paper tells the reader to check that tables and figure values survived text extraction, and to read the PDF pages as images where they didn't.
- [ ] #2 The same guidance tells the reader to confirm each figure an earlier note took from the abstract by searching the full text.
<!-- AC:END -->
