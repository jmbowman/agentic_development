---
id: AD-521
title: Choose the cross-ecosystem package search route that replaces libraries.io
status: To Do
assignee: []
created_date: '2026-12-17T17:40:33Z'
updated_date: '2027-01-01T18:23:12Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-12-17-pypi-and-cross-ecosystem-search-routes.md
  - skills/prior-art-search/references/sources.md
  - AD-477
  - https://github.com/r14dd/patent
  - https://docs.deps.dev/bigquery/v1/
priority: medium
type: search
ordinal: 128000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: be962358-98f4-47c1-bd41-299ec9b6501c
    role: created
    date: '2026-12-17'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
libraries.io is withdrawn (its site redirects to Sonar, and its API answered 403 on 2026-12-09; see the AD-99 note's Related entry), and with it the prior-art skill lost its one search across package ecosystems. The AD-99 quick pass (docs/prior-art/2026-12-17-pypi-and-cross-ecosystem-search-routes.md) found two candidates that work differently. patent (r14dd/patent, MIT or Apache-2.0) fans one query out to each registry's own search, 18 working sources, taking the top 15-50 results from each and re-ranking them by embedding similarity; it can run without an LLM (--fast --json), and its endpoint list and ranking can be borrowed without adopting the tool. deps.dev's BigQuery dataset (CC BY 4.0 for its generated data; descriptions come under each registry's own terms) matches every package description in npm, Cargo, Maven, NuGet, PyPI and RubyGems, exhaustive but unranked, with SQL filters on license, dates and links, and on dependents through its Dependents tables (docs only: the run's one dependents query named a column that doesn't exist and was rejected), at about 19 GB a query when filtered to one snapshot date (about 58 a month within the sandbox's free 1 TiB). They look complementary: registry searches for relevance and breadth by default, deps.dev where recall matters (before a build verdict) or structured filters are needed. Still open: whether to adopt patent as a tool or only borrow its endpoints and ranking into sources.md, and how either fits the skill's ledger (two differently worded queries per route), rate limits and user agent. AD-477 removes the libraries.io route; this task supplies its replacement.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The prior-art skill's sources.md names a route, or set of routes, for needs that span package ecosystems, with each candidate from the AD-99 note classified and the choice recorded in a dated note
- [ ] #2 mise run check passes
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-17: if deps.dev is chosen, its route reuses the BigQuery access tactics that AD-99 writes into sources.md (sandbox only, dry runs, `maximumBytesBilled`, interactive sign-in) and adds no access block or setting of its own. A session that starts this task before AD-99's sources.md change lands coordinates with it.

2026-12-18 (from AD-99's design): under the BigQuery access guards (PRIOR-BQ-006, 007, 009), deps.dev's description search on one snapshot (18.95 GB dry run on 2026-12-14) is 5% under the 20 GB limit on a dry run and carries a cap of about 20.85 GB, so a run admits two such searches, and none once a snapshot passes 20 GB. Adopting deps.dev means narrowing its queries (per ecosystem: `System = 'NPM'` was 8.75 GB) or revisiting the guards through the LLD's BigQuery access row.

2027-01-01 (from AD-477): libraries.io is out of the skill. Until this task picks a route, the only search over several registries at once is ecosyste.ms's Search service, over a selected corpus (see the next note), and ecosyste.ms is for non-work use only (AD-520, AD-587). Whether the chosen route has a required setting decides AD-586.

2027-01-01 (from AD-477, the developer's lead): ecosyste.ms now has a Search service (search.ecosyste.ms, experimental; code at github.com/ecosyste-ms/search), a ranked search over the names and descriptions of about 250,000 selected projects in many ecosystems. AD-477 adds it to the ecosyste.ms route as a complement to the registries' own searches. Compare it here with patent and deps.dev: its corpus is selected and dated (snapshot of 2026-11-02), and "markdown backlog" found one project. Its index can be downloaded (about 65 MB) and searched locally.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: be962358-98f4-47c1-bd41-299ec9b6501c
created: 2026-12-19T01:31:14Z

---

The developer's machine still holds the BigQuery Application Default Credentials set up for the AD-99 run (a sandbox project). If this task doesn't adopt deps.dev, remind the developer they can revoke them with `gcloud auth application-default revoke`.

---

author: be962358-98f4-47c1-bd41-299ec9b6501c
created: 2026-12-19T01:31:15Z

---

An idea from AD-99, not yet raised upstream: patent's PyPI source scrapes the bot-walled search page and reports itself unreachable (src/sources/pypi.rs:1-11 at 4116aad); pipseek's published index could serve as its PyPI data. Raising that with patent is the developer's call, once the routes work locally.

---

author: 139287da-95d5-44f7-995d-1d29b28c6d8c
created: 2026-12-20T13:22:24Z

---

BigQuery's docs now live at docs.cloud.google.com; WebFetch on a cloud.google.com docs URL gets only a 301. The plain-text pages are exact: https://docs.cloud.google.com/bigquery/docs/errors.md.txt (the error-reason table) and .../bigquery/docs/reference/rest/v2/jobs/query.md.txt. The least BigQuery bills for a query is 10 MiB (10,485,760 bytes): a real query's totalBytesBilled in the AD-99 run was an exact multiple of 2^20. This matters if deps.dev is adopted under the BigQuery access guards.

---
<!-- COMMENTS:END -->
