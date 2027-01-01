---
id: AD-375
title: Make the libraries.io jq filter in sources.md show error responses
status: Done
assignee: []
created_date: '2026-11-28T13:42:14Z'
updated_date: '2027-01-01T18:49:29Z'
labels: []
milestone: m-3
dependencies: []
references:
  - skills/prior-art-search/references/sources.md
  - AD-325
priority: low
type: bug
ordinal: 61000
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 7157dd5d-780c-45f6-b77a-c279a28515c2
    role: created
    date: '2026-11-28'
  - agent: claude-code
    id: ac64b383-1890-476b-ac16-8ce8f64bea31
    role: finished
    date: '2027-01-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The libraries.io row of skills/prior-art-search/references/sources.md tells the agent to drop the whole-text licenses field with `jq 'map(del(.licenses))'`. That works only on a result array: libraries.io answers an error (a rejected key, a rate limit) with a JSON object, on which the filter fails with a jq error and hides the message. The agent then cannot apply the rejected-key stop rule (SKILL.md, sources.md "When a route fails") or the rate-limit wait, and may resend blind. Found in the AD-325 review (wave 5) and deferred.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The libraries.io row's filter passes a response that is not an array through unchanged, or the row says to read an error object as it is
- [ ] #2 An agent following the row sees a rejected-key or rate-limit message from libraries.io
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-09: libraries.io appears withdrawn (API 403, site redirects to sonarsource.com; librariesio/libraries.io#3625). AD-477 revises the libraries.io route in sources.md; check it before doing this task, which may no longer be needed.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 7157dd5d-780c-45f6-b77a-c279a28515c2
created: 2026-11-29T00:00:38Z

---

Unverified premise: the review reasoned from jq semantics that libraries.io answers an error with a JSON object; nobody sent a request to check. Confirm the shape of an error response (rejected key, rate limit) before choosing the fix.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moot: libraries.io shut down and AD-477 removed its row from sources.md, so there is no filter to correct.
<!-- SECTION:FINAL_SUMMARY:END -->
