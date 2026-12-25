---
id: AD-67
title: 'Extend the harvester: adaptive 429 backoff, substitute handover, more lookups'
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-25T05:07:28Z'
labels:
  - issue
  - partly-done
milestone: m-3
dependencies: []
references:
  - https://github.com/jmbowman/agentic_development/issues/157
  - skills/prior-art-search/scripts/harvest.py
  - docs/tool-feedback/paper-search-mcp.md
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #157 comments: Semantic Scholar still throttles under its keyed limit (about half of requests got 429 at one request per 3.5-10 s), so the harvester needs backoff that adapts to 429s on top of the rate bucket and, when a route stays throttled, a handover to a substitute (OpenAlex cites: filter returned the citing works in one request). Also route exact-title, open-access and recommendation lookups through skills/prior-art-search/scripts/harvest.py, summarize or cap queries per call so output does not overflow, and try arXiv HTML then PDF. The current harvester skips remaining queries after one failure by design.

**Why it matters:** Literature searches survive throttling without losing queries.

**Why an agent:** code change with measured evidence in the issue

**Status when filed (partly-done):** harvester landed in #244 (49b1ff9) covering keyword search and citations; these extensions remain
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code 5d9e0a83-28f1-4b14-8c64-73f40c02fd09
created: 2026-12-25T05:07:28Z

---

AD-533's trials, 2026-12-24: arXiv throttling came and went within half an hour. It answered 429 or timed out from 05:20Z to 05:44Z, and an 11-minute wait between two calls wasn't enough. From 05:46Z, 17 title searches about 3 seconds apart all succeeded. Each throttled query made the harvester skip the rest of its call, so query order decided which papers were searched. One late retry of the skipped queries would have recovered them.

---
<!-- COMMENTS:END -->
