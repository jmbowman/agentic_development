---
id: AD-99
title: Run a quick-pass search on PyPI's BigQuery dataset as a route
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-19T01:31:14Z'
labels:
  - loose-end
milestone: m-3
dependencies:
  - AD-98
references:
  - skills/prior-art-search/references/sources.md
priority: medium
type: search
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f4b2080f-847f-4a0d-a503-34339722eeb7
    role: created
    date: '2026-11-16'
  - agent: claude-code
    id: be962358-98f4-47c1-bd41-299ec9b6501c
    role: worked
    date: '2026-12-17'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Run the prior-art-search quick pass: check the columns, size and query cost (summary and keywords) of bigquery-public-data.pypi.distribution_metadata (docs.pypi.org/api/bigquery), search for tools that wrap it, and check whether BigQuery's public datasets cover other useful software catalogs. Record the result in a dated note and, if adopted, propose a sources.md change through LID.

**Why it matters:** May give the skill a far better PyPI search route than the web index.

**Why an agent:** search work the skill defines
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-17: AD-98 ruled Google Cloud acceptable, BigQuery sandbox only (no billing account). Run every query with maximum_bytes_billed set and dry-run first to measure the real scan size of name/summary/keywords (estimated 10-30 GB) and of description, recording both in the note. The developer authenticates interactively (gcloud auth application-default login); no key file. Priority raised to medium because libraries.io, the only scriptable PyPI keyword search, is withdrawn (AD-477).

2026-12-17: quick pass run; note at docs/prior-art/2026-12-17-pypi-and-cross-ecosystem-search-routes.md. Developer ruled pipseek's index the PyPI keyword route and PyPI's BigQuery table the route for classifier, date, dependency and README searches; the cross-ecosystem route moved to AD-521. Left: the sources.md change through LID.

2026-12-17: this task's sources.md change owns the PyPI row, including replacing its libraries.io sentence with the pipseek and BigQuery route. It also owns the BigQuery access tactics that every BigQuery route shares: the sandbox only, with no billing account; a dry run before each new query shape; `maximumBytesBilled` on every query; interactive `gcloud auth application-default login`; no use from cloud sessions. AD-477 removes the rest of the libraries.io route. AD-521 reuses these tactics if it adopts deps.dev.

2026-12-18: pipseek's GPL-3.0 covers its code, not the index its build publishes. The route only downloads pypi-index.tsv.gz and searches it, so the license doesn't reach this Apache-2.0 repo. The sources.md route says to download the index into tmp/ at search time and never commit or redistribute it (the file states no data license of its own), and not to copy pipseek's code into this repo; write any index builder of our own from scratch, or borrow from MIT or Apache-2.0 sources such as patent.

2026-12-18: README (description) search is a later experiment, not part of this task's sources.md change. Try it only after agents have used the simpler routes (pipseek's index, BigQuery name/summary/keywords) on real searches long enough to judge their result quality. Costs as measured: 159 GB a README query (97 GB for the last two years), so at a typical 80-200 PyPI queries a month, README search on every query would cost about $50-175 a month and need a billing account; one combined query per search about $13-17. The free design to try first: one monthly 159 GB query selecting each project's latest name, summary and description, downloaded to tmp/ (reading query results is free) and searched locally; its download size is unmeasured. Quality is unmeasured too: READMEs should raise recall but bring much more noise unranked, so test one README query (about a seventh of the free month) on a past search with a known answer, against its summary-only hits, and consider requiring a match in name, summary or keywords, ranking by search words matched, or using README hits only to re-rank summary hits.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: be962358-98f4-47c1-bd41-299ec9b6501c
created: 2026-12-19T01:31:14Z

---

From the AD-99 run (2026-12-17), a BigQuery access recipe for the route: the `bq` CLI ignores Application Default Credentials and wants a separate `gcloud auth login`. With ADC alone, call the REST API: `TOK=$(gcloud auth application-default print-access-token)`, sending `Authorization: Bearer $TOK` and `x-goog-user-project: <project>`. Dry run: POST `{"configuration":{"dryRun":true,"query":{"query":...,"useLegacySql":false}}}` to `https://bigquery.googleapis.com/bigquery/v2/projects/<project>/jobs`; the byte count is at `statistics.totalBytesProcessed`. Capped query: POST `{"query":...,"useLegacySql":false,"maximumBytesBilled":"<bytes>"}` to `.../projects/<project>/queries`; `totalBytesBilled` is at the top level. ADC also needs a quota project (`gcloud auth application-default set-quota-project <project>`), or BigQuery may reject the calls.

---
<!-- COMMENTS:END -->
