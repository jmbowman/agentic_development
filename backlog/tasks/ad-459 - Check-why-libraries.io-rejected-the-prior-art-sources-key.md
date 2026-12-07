---
id: AD-459
title: Check why libraries.io rejected the prior-art-sources key
status: To Do
assignee: []
created_date: '2026-12-07T05:32:02Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-12-06-external-tracker-blockers.md
priority: low
type: chore
ordinal: 98000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: d6ba4099-5780-4c99-ab21-c552eb23e7fa
    role: created
    date: '2026-12-07'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
On 2026-12-06, every libraries.io search request with the key from .config/prior-art-sources.toml got HTTP 403 "Forbidden" with no sign of a rate limit, so the route counted as "key rejected". Either the key is invalid or expired, or something else blocked the requests. This wasn't checked.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 libraries.io answers a search with the configured key, or the settings file drops the key.
<!-- AC:END -->
