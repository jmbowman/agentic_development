---
id: AD-55
title: Update sources.md route guidance from the November searches
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2027-01-01T15:47:45Z'
labels:
  - issue
  - partly-done
milestone: m-3
dependencies: []
references:
  - https://github.com/jmbowman/agentic_development/issues/158
  - skills/prior-art-search/references/sources.md
  - https://github.com/jmbowman/agentic_development/issues/260
  - skills/prior-art-search/references/sources.md:31
  - skills/prior-art-search/SKILL.md:81
priority: medium
type: docs
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #158 and comments list route behavior to fold into skills/prior-art-search/references/sources.md: Semantic Scholar throttling (15-20 s spacing; throttles even with key) and the key request form; OpenAlex lacks reference lists for arXiv-only preprints (workarounds: parse arxiv.org/html/<id>, Semantic Scholar citations, grep for repo links); arXiv https and 429 fallbacks, batches of about 8; Zenodo robots rules; publisher PDFs recorded as open, not machine-retrievable; raw Markdown vendor docs (docs.github.com/api/article/body, jsDelivr gh/); PyPI JS challenge so use libraries.io, ecosyste.ms for dependents; GitHub search needs both star-floor and sort=updated runs, and never record private repos; Codeberg 429 treated as unavailable; GitLab mirror noise; crates.io keyword advice; catalog noise; one query per vendor; summaries are leads only; topic vocabulary hints. Done means those rows, rate limits and access text are updated and checks pass.

**Why it matters:** Searches stop rediscovering broken routes.

**Why an agent:** documentation edit from written evidence

**Status when filed (partly-done):** commits 2d835c7 and aec8b25 changed sources.md; lib.rs, aitoolnet trigger and marketplaces rows already exist, but arXiv HTML reference workaround and Zenodo guidance were not found by grep
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-17 (AD-99): libraries.io is withdrawn, so drop the "use libraries.io" item. PyPI's keyword search is now pipseek's index, with PyPI's BigQuery table for classifier, date, dependency and README searches (docs/prior-art/2026-12-17-pypi-and-cross-ecosystem-search-routes.md). AD-99 writes that route into sources.md, and AD-477 removes the libraries.io route. The ecosyste.ms dependents item is unaffected.

2027-01-01 (from AD-477, whose comments hold the evidence): the route tips AD-477 collected but did not take, to fold in here. npm: the keywords: qualifier finds more than free text, though its backlinks keyword returns mostly spam. crates.io: keyword= listings found the most candidates, q= returns thousands of loosely ranked hits. GitHub: short candidate names make poor code-search terms; run exact topic: searches in round 1; when the need is about how something works, search code for a phrase the text itself would use. Semantic Scholar: put the most important seed first and run lookups before recommendations. arXiv: queries ANDing three or more terms often come back empty; export.arxiv.org needs https. Downloads: give curl --max-time, and check each full text with file, since a challenge page can be saved as a .pdf. OpenAlex raw records hold the abstract only as abstract_inverted_index. Source reading (verification.md): gh api repos/<owner>/<repo>/tarball/<sha> pins a commit without a clone.

2027-01-01 (from AD-477): the GitHub routes now search through gh api (the GitHub search section of sources.md), so this task keeps no gh search item; ecosyste.ms stays the source for dependents, under the conditions in the prior-art-search design (Decisions row ecosyste.ms by script).

2027-01-01 (from review wave 61 of AD-477's change): rows whose request returns JSON don't say how much comes back or how to read it. npm's, sent as given, returned 250 packages in 250 KB on one line, with the total last. Past agents set a page size and filtered by themselves (56 and 57 of 57 commands in December's transcripts), so this only saves them the step. For npm, replace the start of the Tactics cell, up to "is refused.", with: `https://registry.npmjs.org/-/v1/search?text=<terms>&size=50`, saved to a file and read with `jq -r '.total, .objects[].package["name","description"]' <file>` (without `size`, one response held 250 packages and 250 KB); a text longer than 64 characters is refused. Then measure one response for each of GitLab, crates.io, AUR, MCP Registry, Skill directories, OpenAIRE, Crossref, Zenodo, Europe PMC and Hugging Face papers, and where it is large give a page size and a filter the same way. Keep each filter free of pipes, since a table cell can't hold one unescaped.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 37563844-7324-4e49-be68-9162b08ccf52
created: 2026-11-22T22:04:00Z

---

Also fold in the tactic from the 2026-11-15 comment on #158 (https://github.com/jmbowman/agentic_development/issues/158#issuecomment-6902121974): begin each web route (general web search, awesome lists, alternatives pages) with a short, broad query, then narrow it with the vocabulary the first results use. It adds to the 2-3 differently worded queries rule. Source: https://www.anthropic.com/engineering/multi-agent-research-system

---

author: 7157dd5d-780c-45f6-b77a-c279a28515c2
created: 2026-11-28T13:43:20Z

---

AD-325 (slice 1) covered part of this: sources.md's OpenAlex row now says a publisher copy listed as open can still refuse a scripted fetch (ACM 403) and to read the institution's copy or arXiv's HTML instead; the GitHub rate-limit entry now gives the secondary limit, 6-second spacing and a minute's wait before the retry. The other items here remain.

---
<!-- COMMENTS:END -->
