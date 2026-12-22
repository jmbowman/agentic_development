---
id: AD-527
title: Try README search over PyPI's BigQuery table for the prior-art skill
status: To Do
assignee: []
created_date: '2026-12-19T04:32:42Z'
labels:
  - loose-end
milestone: m-3
dependencies:
  - AD-99
references:
  - docs/intent/prior-art-search/prior-art-search-design.md
  - docs/prior-art/2026-12-17-pypi-and-cross-ecosystem-search-routes.md
priority: low
type: search
ordinal: 133000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 139287da-95d5-44f7-995d-1d29b28c6d8c
    role: created
    date: '2026-12-18'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The PyPI routes (pipseek's index and PyPI's BigQuery table, docs/intent/prior-art-search/prior-art-search-design.md, PyPI and BigQuery routes) search names, summaries and keywords only. README text (the table's description column) should raise recall but brings far more noise, unranked, and scans 159 GB a query (97 GB for the last two years), over the skill's 20 GB scan guard and about a seventh of the sandbox's free month, so the routes leave it out. Once agents have used the simpler routes on real searches long enough to judge their results, try the free design first: one monthly 159 GB query selecting each project's latest name, summary and description, downloaded (reading results is free) and searched locally; its download size is unmeasured. Test one README query on a past search with a known answer against its summary-only hits, and weigh requiring a match in name, summary or keywords, ranking by search words matched, or using README hits only to re-rank summary hits. Costs and the plan come from AD-99's notes (docs/prior-art/2026-12-17-pypi-and-cross-ecosystem-search-routes.md).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A dated note records the README query's recall and noise against summary-only hits on a past search, and whether to add README search to the routes
<!-- AC:END -->
