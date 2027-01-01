---
id: AD-459
title: Check why libraries.io rejected the prior-art-sources key
status: Done
assignee: []
created_date: '2026-12-07T05:32:02Z'
updated_date: '2027-01-01T18:49:29Z'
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
  - agent: claude-code
    id: ac64b383-1890-476b-ac16-8ce8f64bea31
    role: finished
    date: '2027-01-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
On 2026-12-06, every libraries.io search request with the key from .config/prior-art-sources.toml got HTTP 403 "Forbidden" with no sign of a rate limit, so the route counted as "key rejected". Either the key is invalid or expired, or something else blocked the requests. This wasn't checked.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 libraries.io answers a search with the configured key, or the settings file drops the key.
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-09 (AD-460 session): the developer found that libraries.io now redirects to sonarsource.com; its API answered 403 again that day (librariesio/libraries.io#3625). The key isn't the cause: the service appears withdrawn. AD-477 revises the route in sources.md; dropping the key from the settings file meets this task's criterion.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The service has shut down, and the developer removed the key from the settings file on 2027-01-01.
<!-- SECTION:FINAL_SUMMARY:END -->
