---
id: AD-536
title: Script the prior-art skill's BigQuery requests and its settings-state check
status: To Do
assignee: []
created_date: '2026-12-23T02:33:43Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - AD-99
  - AD-68
  - docs/intent/prior-art-search/prior-art-search-design.md
  - docs/review-log/2026-12-20-prior-art-search.md
  - docs/review-log/2026-12-21-prior-art-search.md
priority: medium
type: feature
ordinal: 136000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 9973ae3b-4d79-4bf9-b2a7-03e1d13482bc
    role: created
    date: '2026-12-22'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-99 added PyPI's BigQuery table as a fallback route, with guards the agent follows by hand: a per-command access token from gcloud, the x-goog-user-project header, a response filter that hides the project ID, a dry run first, 20 GB per query, maximumBytesBilled at the dry run plus 10% (at least 10 MiB), 50 GB per run, timeoutMs 60000, maxResults at least the query's LIMIT, cancelling unfinished jobs, and errors classed by HTTP status and reason. It also added an inline python3 -I -c command that prints whether each named setting is set, declined or undecided. Their checks now rest on evals and manual scripts, whose runs spent many review waves on grader mechanics and run-to-run variance. Script the BigQuery requests and the settings-state check, either in the harvester or as scripts of their own, so that pytest can check these specs: PRIOR-BQ-002 to PRIOR-BQ-012 and PRIOR-ACC-024. A script also removes key-name traps such as libraries.io.api_key against librariesio.api_key. AD-68 took only the pipseek-index route; the developer ruled on 2026-12-21 that these two go to a task of their own.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The BigQuery requests and the settings-state check are sent or printed by a script, under the guards the design gives
- [ ] #2 Pytest covers PRIOR-BQ-002 to PRIOR-BQ-012 and PRIOR-ACC-024, and their markers say so
- [ ] #3 mise run check passes
<!-- AC:END -->
