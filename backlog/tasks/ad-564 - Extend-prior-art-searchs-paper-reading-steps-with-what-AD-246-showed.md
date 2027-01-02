---
id: AD-564
title: Extend prior-art-search's paper-reading steps with what AD-246 showed
status: To Do
assignee: []
created_date: '2026-12-25T14:20:11Z'
updated_date: '2027-01-02T00:04:43Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - AD-246
  - AD-533
  - docs/review-log/2026-12-25-prior-art-review-burden.md
priority: medium
type: feature
ordinal: 145000
performer: agent
agent_tier: moderate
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
AD-246 read eight papers in full after a prior-art note had used most of them as abstracts. Three gaps showed in skills/prior-art-search/references/papers.md:

- Finding a copy. The one web search is for the exact title. The two trials of AD-533 found no copy of Inozemtseva and Holmes 2014 or of Scanniello et al. 2014. In AD-246, a search for the title plus the author names and "pdf" listed the first paper on an author page (www.cs.ubc.ca/~rtholmes), and led to the publications page of an author of the second, which holds a 2013 technical report on the same two experiments. Whether the added words made the difference is untested: web search results also vary between runs.
- Correcting restatements. The skill says to update the paper's own entry in the note when a full text changes what was reported, and nothing about other places that repeat the claim. In AD-246 a search by paper name missed two of them: a line in the same note, and an outbox draft that made the claim without naming a paper. Reading the whole note, and searching by the wording of the claim, found both.
- Extracting prose. papers.md names pdftotext -layout, which keeps table columns. On a two-column paper it interleaves the columns, so sentences read as nonsense and phrase searches miss them. pdftotext without -layout gave the prose in reading order.

The steps are specified by PRIOR-LIT-018 to PRIOR-LIT-034, which are open until the eval runs of AD-546 show them, so check whether to change their text before or after those runs.

**Why it matters:** a missed copy leaves a claim resting on an abstract, and a missed restatement leaves the overstated claim in use after the note is corrected.

**Why an agent:** a small design, spec and skill-text change with the evidence at hand
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The skill says how to word the web search for a copy, and to look on an author publications page for another version of the paper
- [ ] #2 The skill says that when a full text narrows a saved claim, the agent re-reads the whole note and searches the other notes, tasks and drafts by the wording of the claim as well as the name of the paper
- [ ] #3 The skill says which pdftotext form to use for prose and which for tables
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 31e70ce8-b2e2-446c-837e-a23f48c40d1a
created: 2027-01-02T00:04:43Z

---

The 2027-01-01 supplied-papers slice read 23 papers in full (three prior-art notes) and found more for papers.md's reading steps:
- pdftotext (with or without -layout) silently drops pages that have no text layer, and most of the text on some pages: the extracted text just starts mid-paper or jumps a page. A per-page word count (pdftotext -f N -l N file - | wc -w) shows such pages; read them as images.
- Papers disagree with themselves, a table or figure against the text (Cipriano et al. 2026's preference split, Botafogo et al. 1992's stratum and link counts, de Jong & van der Hulst 2002's Table 3, Piccardi et al. 2023's search share). Say which source a number comes from.
- An abstract-only row can credit the abstract with a finding only the body has (Zong et al. 2022's row did). Check the abstract itself, not only the row.
- A 'Worth retrieving manually' blurb can overstate the paper (Revere & Blustein 2020's 'keyboard-friendly', the realm-1.5 paper's 'counter-evidence on N1'). Read against the note's need, not the blurb.
- A listed paper may have no Papers-table row yet (Muller et al. 2017 in the cross-repo note), and a note's table columns can differ from the template's; read the note's own header first.

---
<!-- COMMENTS:END -->
