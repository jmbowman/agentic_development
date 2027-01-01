---
id: AD-520
title: >-
  Decide whether the prior-art skill keeps its ecosyste.ms route given
  ecosyste.ms's terms
status: Done
assignee: []
created_date: '2026-12-17T06:25:26Z'
updated_date: '2027-01-01T18:49:30Z'
labels:
  - prior-art
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-12-17-repo-enrichment-for-candidates.md
  - skills/prior-art-search/references/sources.md
  - https://ecosyste.ms/terms
  - https://ecosyste.ms/api
priority: medium
type: decision
ordinal: 114000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d4c3158-f113-46f4-8b12-5101015f6f21
    role: created
    date: '2026-12-17'
  - agent: claude-code
    id: ac64b383-1890-476b-ac16-8ce8f64bea31
    role: finished
    date: '2027-01-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-88 search read ecosyste.ms's terms on 2026-12-15 (docs/prior-art/2026-12-17-repo-enrichment-for-candidates.md, Limitations and Could not verify). Section 9 says users will not develop or use third-party applications that interact with the platform without prior written consent, including scripts designed to scrape or extract data; section 11(c) grants a license for personal use only and excludes data mining, robots or similar data gathering. Its API page, by contrast, invites programmatic access with a polite pool and a common pool. skills/prior-art-search/references/sources.md sends agents to ecosyste.ms by script in three places: the ecosyste.ms route row, the libraries.io row's dependents tactic, and the rate-limit line. Options: drop the route; keep it pending the operator's written consent (ask the operator first); keep it as a manual, non-scripted route. The answer may reopen the note's ecosyste.ms row, which rejects the service on H1. AD-477 also revises the libraries.io row. The ruling also governs the Decisions & Alternatives row "How source routes were chosen" in docs/intent/prior-art-search/prior-art-search-design.md, which names ecosyste.ms as the replacement for libraries.io's dependents; and it may change AD-55's "ecosyste.ms for dependents" item, AD-519's packages/lookup fact, and evals/README.md's `WebFetch(domain:packages.ecosyste.ms)` allowance.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The ruling is recorded in that LLD row and in sources.md (the route kept, changed or removed, with the reason), or in a decision doc they cite
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Kept, within the free plan that https://ecosyste.ms/pricing offers: at most 60 requests a run, with credit, and not in searches for work or a commercial product. The ruling is the Decisions row "ecosyste.ms by script" in docs/intent/prior-art-search/prior-art-search-design.md, and sources.md carries it. AD-587 asks the operator about use at work.
<!-- SECTION:FINAL_SUMMARY:END -->
