---
id: AD-482
title: >-
  Fold GitHub commit and code search pacing and quoting into prior-art-search's
  sources
status: Done
assignee: []
created_date: '2026-12-10T12:58:14Z'
updated_date: '2027-01-01T18:49:29Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-12-09-agentic-success-stories.md
priority: low
type: chore
ordinal: 103000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f80bed8e-2f54-48ef-93c5-4a29ac4d5c23
    role: created
    date: '2026-12-10'
  - agent: claude-code
    id: ac64b383-1890-476b-ac16-8ce8f64bea31
    role: finished
    date: '2027-01-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
In the AD-350 search (2026-12-09), GitHub commit search hit its secondary rate limit after two requests sent 7 seconds apart, though the skill's sources reference spaces GitHub searches 6 seconds apart; a loop that didn't stop at the first 403 sent four more requests. Separately, `gh search commits` and `gh search code` mangled quoted multi-word phrases (code phrase searches returned no hits), while `gh api -X GET search/commits` or `search/code` with `-f q='"<phrase>" filename:<file>'` worked. Update the GitHub routes and rate limits in skills/prior-art-search/references/sources.md, and the rules block's tactics if they name these commands, through LID.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 sources.md gives commit search its own spacing, at least 20 seconds, and says to stop a loop at the first secondary-rate-limit response
- [x] #2 sources.md's GitHub code and commit search tactics use `gh api -X GET search/...` for quoted phrases
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
sources.md spaces commit searches at least 20 seconds apart, has a loop stop at the first rate-limit response, and sends code and commit searches through gh api -X GET search/..., with a phrase in double quotes inside q.
<!-- SECTION:FINAL_SUMMARY:END -->
