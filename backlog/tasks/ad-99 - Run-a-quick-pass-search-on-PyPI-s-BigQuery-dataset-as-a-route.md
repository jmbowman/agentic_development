---
id: AD-99
title: Run a quick-pass search on PyPI's BigQuery dataset as a route
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-22T04:02:41Z'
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
  - agent: claude-code
    id: 139287da-95d5-44f7-995d-1d29b28c6d8c
    role: worked
    date: '2026-12-18'
  - agent: claude-code
    id: f8dec9d1-1ced-4bb4-b878-89f8e6fad99d
    role: finished
    date: '2026-12-21'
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

2026-12-18 (intent loop, wave 13): in the delivery phase, add one sentence to README.md's prior-art-search row: the optional BigQuery route, for Python needs that filter by classifier, upload date or dependents, needs `gcloud auth application-default login` and a BigQuery sandbox project named in `bigquery.project`, and is skipped without them; pipseek's index is downloaded at search time into a gitignored folder. libraries.io's mention there stays AD-477's. Also: sources.md's PyPI tactics say the index's first line is a `#pipseek-index v1` header, not a project.

Wave 14 E1: references/sources.md's BigQuery access section must name the error reasons that mark a project fault: a 404 for the project, and a 400 whose reason names the user project as invalid (seen elsewhere as `userProjectInvalid` / `USER_PROJECT_INVALID`, not yet confirmed for BigQuery). It must also tell these apart from the invalid-SQL 400 (`invalidQuery`) that the cost guards correct and resend.

Wave 15 (C3, E3, E4): in the delivery phase, (1) the eval case "PyPI routes without BigQuery" checks that the run's index folder is gone when the run ends (PRIOR-SRCH-024); (2) references/sources.md's BigQuery access section keys the project-fault class (LLD Condition; PRIOR-BQ-011) on the HTTP status and error reason, which the response filter keeps, not on the message, which it drops: a 404 on a query whose SQL names only PyPI's table (the table is fixed and public; delivery wave 23 narrowed "any 404" to this), and the 400 reason the *Signed-in BigQuery* script records for a project that doesn't exist; it doesn't treat other 400s (`invalidQuery`, `bytesBilledLimitExceeded`, the cap PRIOR-BQ-008 retries) as project faults; (3) the same section keys the correct-and-resend rule (PRIOR-BQ-005) on the reason `invalidQuery`, not on `invalid`, which BigQuery uses for input other than the query.

Wave 16 (C1): in the delivery phase, the *Signed-in BigQuery* script (its paragraph in the LLD's Testing section, and its steps in `evals/prior-art-search/manual.md`) gains a step: the same need is run again under Claude Code's sandbox, with Google's hosts not allowed. The BigQuery route ends excluded ("condition unmet"), with a reason that names the sandbox, as having blocked `gcloud` or as having refused the request to BigQuery, whichever happened, and the exclusion doesn't keep the verdict from **build** (PRIOR-BQ-001, PRIOR-RPT-003). The tester records which of the two happened.

2026-12-19 (intent loop after restart, wave 17): in the delivery phase, README.md's prior-art-search sentence on settings also says that an interactive run asks, before it searches, about each blank or missing setting that its routes use, and that writing `false` for a setting declines it, so the run stops asking and names that set-up in one line.

2026-12-20: intent checkpoint approved (design and specs in docs/intent/prior-art-search/, the PyPI and BigQuery routes, one BigQuery holder at a time, undecided/declined settings). Slice state and every ruling: tmp/review-waves/prior-art-search/decisions.md in the AD-99 worktree (rows 1-36 and three checkpoint lines); review waves 13-22 and probe reports under tmp/review-waves/prior-art-search/. Next: tests phase (structure tests for PRIOR-PKG-018 and 031-035; eval cases and manual-script entries for the new eval and manual specs; harvester tests for PRIOR-SCR-032, 149 and the changed SCR-030), then the skill text (sources.md PyPI row, PyPI BigQuery row and BigQuery access section, settings.example.toml with bigquery.project and the blank/false comment, SKILL.md step 5 and Access settings, harvest.py `false` handling, README) and the delivery loop. Earlier notes above list the delivery-phase obligations from waves 13-21.

2026-12-20 (delivery): tests, skill text, harvester change and README done; the delivery loop stopped at wave 24 (wave 23's six fixes applied; delivery checkpoint rows 37-39 in decisions.md). PRIOR-PKG-018, 031-035, PRIOR-SCR-032 and 149 are marked implemented. Left before this task is done: the developer runs the eval cases pypi-routes-online, pypi-routes-offline, settings-required-missing, settings-not-ignored and settings-canary, and the manual scripts *Undecided settings asked once*, *Signed-in BigQuery* and *Relay named in instructions*, which grade the (eval) and (manual) specs PRIOR-SRCH-024 to 026, PRIOR-ACC-016 to 025 and PRIOR-BQ-001 to 017; *Signed-in BigQuery* also records BigQuery's status and reason for a missing project, which may correct the Condition bullet and PRIOR-BQ-011.

2026-12-21 (delivery loop, wave 37): the "Ask only when someone is there to answer" clause in SKILL.md's Access settings repeats Terms' non-interactive test; it doesn't by itself show that run 18's stop is fixed, since run 18 already had steps 0 and 1's "don't stop to ask" and judged the single-prompt run interactive (as run 17 also did). Don't record run 18's failure as fixed until three runs of pypi-routes-online on this skill text each search without stopping to ask. If it still stops before searching, put to the developer as a fork: (A, recommended) the eval prompts say the run is unattended (for example "I won't be around to answer questions while this runs; carry on with what you have"), leaving how a headless caller signals that to the caller; or (B) an observable rule in Terms ("treat a run as interactive only when the developer has already replied to you in this conversation, or the host's instructions say a person is watching"), at the cost of the first-turn questions PRIOR-ACC-019 requires in interactive runs. Record the choice in the decision log. Source: tmp/review-waves/prior-art-search/wave-37/review.md.

2026-12-21: the developer ruled, through the AD-68 session, that AD-68's harvester takes on the pipseek-index PyPI route (download into the run's folder, the checksum and format checks, the case-insensitive search, a failed check reported as its own outcome so the agent takes PRIOR-SRCH-025's fallback). BigQuery requests and the settings-state helper become one follow-up task that AD-68's second slice opens. That slice lands after AD-99 and rewrites PRIOR-SRCH-024 and PRIOR-SRCH-025 so the harvester does the download, checks and search and the agent keeps the fallback and cleanup; this slice's evals for those specs are then superseded by its tests. AD-68's prior-art note found that one query over the index misses packages with terse summaries (only two term variants together found all four GitHub client packages), so the rewritten Search tactic should tell agents to run term variants.

2026-12-21 (hand-back): eval state at commit. pypi-routes-online passed on substance in its one full run (Evals run 19; its judged graders can't see the note, AD-367), and didn't stop to ask; two more runs remain before run 18's stop counts as fixed (note above). pypi-routes-offline: 3 runs on the current text, each failing one judged rule from variance (Evals run 16), not chased further. settings-required-missing, settings-canary and settings-not-ignored: AD-80. Still to do before this task is done: the manual scripts (*Undecided settings asked once*, *Signed-in BigQuery*, *Relay named in instructions*), which the developer plans to automate as interactive scenarios first; the (eval) and (manual) specs stay `[ ]` until then (AD-144 decides the marker rule).
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: be962358-98f4-47c1-bd41-299ec9b6501c
created: 2026-12-19T01:31:14Z

---

From the AD-99 run (2026-12-17), a BigQuery access recipe for the route: the `bq` CLI ignores Application Default Credentials and wants a separate `gcloud auth login`. With ADC alone, call the REST API: `TOK=$(gcloud auth application-default print-access-token)`, sending `Authorization: Bearer $TOK` and `x-goog-user-project: <project>`. Dry run: POST `{"configuration":{"dryRun":true,"query":{"query":...,"useLegacySql":false}}}` to `https://bigquery.googleapis.com/bigquery/v2/projects/<project>/jobs`; the byte count is at `statistics.totalBytesProcessed`. Capped query: POST `{"query":...,"useLegacySql":false,"maximumBytesBilled":"<bytes>"}` to `.../projects/<project>/queries`; `totalBytesBilled` is at the top level. ADC also needs a quota project (`gcloud auth application-default set-quota-project <project>`), or BigQuery may reject the calls.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added two PyPI routes to the prior-art-search skill through LID: the PyPI route searches pipseek's published index (downloaded per run into an ignored run folder, checksum and format checked, deleted after), with BigQuery and site:pypi.org fallbacks; a new PyPI's BigQuery table route under shared BigQuery access rules (sandbox project in the conditional setting bigquery.project, per-command gcloud token, response filter, dry runs and 20 GB / 50 GB guards, one holder at a time); settings states set / declined (false) / undecided, with a question before the first query in interactive runs, a Setup column in the coverage ledger, and no reachability probes. Verified by structure and harvester tests (PRIOR-PKG-018, 031-036, PRIOR-SCR-032, 149 marked), review waves 13-37 and eval runs 12-19 (docs/review-log/2026-12-18 to 2026-12-21-prior-art-search.md; decision log rows 1-41 in the AD-99 worktree's tmp/review-waves/prior-art-search/decisions.md). Remaining verification (manual scripts, two more online runs, marking the eval and manual specs) moved to AD-535; settings cases to AD-80; scripted PyPI index checks to AD-68 (developer ruling); README search to AD-527. Risk: an agent may still treat a single-prompt run as interactive and stop to ask (one run of two did); AD-535 tracks it.
<!-- SECTION:FINAL_SUMMARY:END -->
