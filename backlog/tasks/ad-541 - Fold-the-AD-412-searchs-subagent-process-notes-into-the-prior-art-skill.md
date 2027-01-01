---
id: AD-541
title: Fold the AD-412 search's subagent process notes into the prior-art skill
status: To Do
assignee: []
created_date: '2026-12-24T01:17:40Z'
updated_date: '2027-01-01T15:59:28Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - >-
    backlog/tasks/ad-458 -
    Fold-the-AD-336-searchs-subagent-process-notes-into-prior-art-searchs-briefs.md
  - docs/prior-art/2026-12-14-prose-rule-enforcement.md
priority: medium
type: docs
ordinal: 139000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 287f2bdb-5703-44ca-bdb4-b7676be64e10
    role: created
    date: '2026-12-24'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-412 prior-art run (docs/prior-art/2026-12-14-prose-rule-enforcement.md) saved its subagents' process notes; several are friction a later run will hit again. Fold them into the prior-art-search skill's briefs, sources and harvester docs, as AD-458 and AD-477 did for earlier runs.

Briefs: a brief that cites a commit names the clone folder (the run had two Reconc clones at different commits); cite each source file from its own cat -n or grep -n, since cat -n of several files numbers lines across them.
Tactics: Zenodo files come from the version record ID, not the concept DOI's; pushed:> with sort-by-updated returns a different set from sort-by-stars, not a date-narrowed one; web-search summaries invent repo paths, so their 404s aren't evidence a repo is gone.
Harvester: get runs write no ledger line; send each harvester batch in its own Bash call, so a rate-limit outcome stops the next.
Records: match candidates by url, not candidate; keep queries an array; use fixed route names; strip arXiv vN before checking the known-papers list.
Waits: a foreground wait over about 180 s is moved to the background; pgrep -f matches its own wait loop, so wait on output or marker files.

Source: this session's subagent notes (not in the repo); the points above restate them.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The skill's subagent brief guidance covers naming clone folders and per-file line citations
- [ ] #2 sources.md gives the Zenodo version-record route
- [ ] #3 The harvester or its docs account for get runs in the ledger, and harvester.md says to send each batch in its own call
- [ ] #4 The subagent record definitions name url as the match key, queries as an array and a fixed set of route names
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2027-01-01 (from AD-477): the OpenAIRE v2 endpoint and the GitHub code search form left this task. AD-477 covers both, and the prior-art-search design (Decisions row GitHub search command) rules out gh search in favour of gh api.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: ba139fd8-fb05-4344-8583-4bee78c1f268
created: 2026-12-25T01:00:53Z

---

From AD-400: one Zenodo paper can appear under two record numbers, so match by title as well. papers.cool's per-paper pages have abstracts that Hugging Face papers lacks. An abstract can state a remedy that no experiment in the paper tests (2604.20911), so check before recording it as tested.

---

author: claude-code 5d9e0a83-28f1-4b14-8c64-73f40c02fd09
created: 2026-12-25T05:07:29Z

---

Two search tactics from the AD-533 trials (2026-12-24):
- A web-search tool's written summary can call off-limits copies full-text sources, or give a wrong article link. Work from the list of links, and check each host.
- While arXiv is throttled, an OpenAlex `get` with the arXiv DOI can still confirm a paper's title and authors. For some papers it returns the published record.

---

author: claude-code 581f3e60-1a92-497f-a76b-e9b092bab173
created: 2026-12-27T22:08:46Z

---

From the AD-90 search (2026-12-25), two points:
- Recording a claim from a full text: also record every arm, baseline and sensitivity check behind it, those in appendix tables included. A record can match its figures and still mislead. In the AD-90 loop most figures matched the papers, yet three review waves and a check of twelve papers against their full texts kept finding arms left out, and two records had errors of fact. references/papers.md asks only for the numbers of the abstract to be checked.
- Web search ignored `site:codeberg.org` and returned no Codeberg pages. The plain word "codeberg" in the query did slightly better (one hit). Neither of two queries aimed at alternativeto.net returned any of its pages.

---

author: claude-code 45004644-dea7-446b-aef6-ab7f3231680d
created: 2026-12-30T00:22:31Z

---

From AD-551 (2026-12-25), where each of the first five review waves found evidence that the note had misread. (1) For a claim the verdict rests on, read the body of the paper, not the search record or the abstract. (2) Check what the claim says in words, its scope and its stated causes, as well as its figures: a sentence whose figures matched said the opposite of the paper. (3) Before saving, compare the candidate names in the records with the rows of the note: one serious candidate had no row. (4) Wrap the lines of saved paper texts: with a paragraph on each line, a search or a line range overflowed the output limit for many readers. (5) Have searchers save whole listings to a file instead of cutting them short, and reply with counts instead of repeating the records.

---
<!-- COMMENTS:END -->
