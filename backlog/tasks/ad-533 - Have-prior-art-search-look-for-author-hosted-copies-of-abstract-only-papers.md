---
id: AD-533
title: Have prior-art-search look for author-hosted copies of abstract-only papers
status: To Do
assignee: []
created_date: '2026-12-21T16:24:41Z'
updated_date: '2026-12-24T01:52:17Z'
labels:
  - prior-art
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-12-19-human-review-across-the-process.md
  - skills/prior-art-search/SKILL.md
priority: medium
type: feature
ordinal: 135000
performer: agent
effort: M
agent_tier: moderate
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 1d8d2a34-b725-484d-8130-ff5f883ed650
    role: created
    date: '2026-12-21'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The skill allows full text from a copy the author or their institution hosts, but its only route to one is OpenAlex's open-access resolver (get by DOI). In the human-review search (docs/prior-art/2026-12-19-human-review-across-the-process.md) the resolver reported two decisive papers as not open access: Yu et al. 2024 (10.1007/s10664-024-10443-x) and Kemerer and Paulk 2009 (10.1109/TSE.2009.27). Both went to Worth retrieving manually, and the developer then found author-hosted copies with a title search. On 2026-12-21 one web search per exact title found both (rebels.cs.uwaterloo.ca and a UWSpace thesis copy; sites.pitt.edu/~ckemerer), and curl with the skill's user agent fetched each PDF with HTTP 200 and no robots.txt. Other gaps from the same run: ACM's open copies refused scripted fetches (403) for two papers whose arXiv preprints the papers themselves name (2208.04259, 2202.04586), and a University of Bath portal copy refused a scripted fetch that the developer then downloaded by hand. Open questions for the change: which hosts count as author- or institution-hosted (personal and lab pages, institutional repositories, arXiv and SSRN preprints, as against ResearchGate and Academia.edu uploads, whose consent the skill can't check); which papers get the step (each abstract-only paper that bears on a hard criterion or the verdict, before it is listed for manual retrieval) and its budget; how the note records where a copy came from. The Obtain tasks give a test set for how many gaps the step fills: the open ones (AD-223, AD-246, AD-247, AD-279, AD-340) and AD-530, now done, whose author-hosted copies are known.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The skill tells searchers how to look for an author- or institution-hosted copy of an abstract-only paper that bears on the verdict before listing it as worth retrieving manually, and which hosts count
- [ ] #2 A trial over the papers listed in the Obtain tasks reports how many the step finds, and the review log records it
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-21 check, the evidence for the description: one Claude Code web search per exact title found author copies on the first page of results. For Yu et al. 2024: the REBELs lab page (rebels.cs.uwaterloo.ca), a UWSpace thesis copy and a dspacemainprd01.lib.uwaterloo.ca bitstream. For Kemerer and Paulk 2009: sites.pitt.edu/~ckemerer/PSP_Data.pdf, with academia.edu and ResearchGate copies beside it. curl with the skill's user agent got HTTP 200 application/pdf for https://rebels.cs.uwaterloo.ca/papers/emse2024_yu.pdf (794,306 bytes) and https://sites.pitt.edu/~ckemerer/PSP_Data.pdf (6,450,193 bytes); robots.txt answered 404 on both hosts. OpenAlex's records for 10.1007/s10664-024-10443-x gave is_oa false, oa_status closed, with no repository full text; its get for 10.1109/TSE.2009.27 on 2026-12-19 printed 'not open access'.
<!-- SECTION:NOTES:END -->
