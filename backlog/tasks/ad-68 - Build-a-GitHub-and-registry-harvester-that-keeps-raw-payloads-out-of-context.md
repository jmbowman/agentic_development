---
id: AD-68
title: Build a GitHub and registry harvester that keeps raw payloads out of context
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-23T02:33:43Z'
labels:
  - issue
milestone: m-3
dependencies: []
references:
  - https://github.com/jmbowman/agentic_development/issues/157
  - skills/prior-art-search/scripts/harvest.py
  - docs/intent/prior-art-search/prior-art-search-design.md:517
  - docs/prior-art/2026-12-15-github-and-registry-search-clients.md
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #157 item 1 beyond literature: a per-service harvester for GitHub search and the package registries that paces, retries, inserts keys itself, writes raw results to disk and ledger lines from what actually ran, and prints a compact summary. A throwaway GitHub harvester written for the #167 search worked and kept raw payloads out of context but lived in a gitignored tmp directory. Productize it in skills/prior-art-search/scripts/ with tests. Do a quick prior-art pass first.

**Why it matters:** Removes the largest token cost from software routes.

**Why an agent:** scripted tooling
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 9973ae3b-4d79-4bf9-b2a7-03e1d13482bc
created: 2026-12-23T02:33:43Z

---

Slice 2 inputs (2026-12-22 wrap-up):
- Scope: the developer ruled on 2026-12-21 that the harvester also scripts the pipseek-index PyPI route (PRIOR-SRCH-024 and 025, which landed with AD-99 in b13411d): download the index and its .sha256 into the run's folder through the paced transport, run AD-99's checks (checksum, decompression, the '#pipseek-index v1 <unix time>' header, four tab-separated columns, at least 500,000 lines, built no more than 7 days before the run), search name, summary and keywords case-insensitively, and report a failed check as a distinct outcome so the agent takes PRIOR-SRCH-025's fallback. BigQuery requests and the settings-state check are a separate task.
- GitHub default for intake: plain REST through the harvester's own session, with no client library. The prior-art note found nothing a library adds for these searches, and the AD-64 session's evidence agrees.
- GitHub limits, as the AD-64 search reports them: REST core 5,000 an hour; search 30 a minute, with searches spaced 6 s apart, since about 15 sent 3 s apart tripped the secondary limit; code search 10 a minute; GraphQL counted in points, 5,000 an hour and 2,000 a minute. Register them in a form a second script (AD-64's enricher) can reuse. After a 403 or 429, wait as long as retry-after says, or at least a minute when it says nothing. A throttled search shows as a failed or skipped outcome, never as an empty result.
- Redaction covers only settings-file values, so add the GitHub token (from gh auth token or GITHUB_TOKEN) to the redactor's values.
- PyPI index searches need term variants run together: neither 'github'+'api' nor 'github'+'api client|rest client|sdk' alone found all four GitHub client packages.
- AD-412's measured context costs (rounds 1-2, about 158M cache-read tokens over 10 subagents): source reads 27%, whole READMEs read for screening 24%, hand-written JSON records 23%, license diffs 7%.

---
<!-- COMMENTS:END -->
