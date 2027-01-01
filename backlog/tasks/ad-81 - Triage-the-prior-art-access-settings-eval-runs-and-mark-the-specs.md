---
id: AD-81
title: Triage the prior-art access-settings eval runs and mark the specs
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2027-01-01T19:14:21Z'
labels:
  - spec
milestone: m-3
dependencies:
  - AD-80
references:
  - docs/intent/prior-art-search/prior-art-search-specs.md:109-125
  - docs/review-log/README.md
priority: medium
type: review
performer: agent
agent_tier: strong
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Triage the settings cases' output, fix faults, append the review-log row, update `evals/prior-art-search/latest-results.md`, and mark PRIOR-ACC-001 to -009, -012, -013, -015, PRIOR-SRCH-014, -016, PRIOR-SRC-007 and PRIOR-SRC-010 `[x]` once they pass.

**Why it matters:** Closes the access-settings spec gaps.

**Why an agent:** triage and doc updates are agent work
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23: settings-not-ignored triaged (review log 2026-12-23-prior-art-search.md, Evals 20-24): no run recorded the ignore-line question as unanswered. No spec marked.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code ac64b383-1890-476b-ac16-8ce8f64bea31
created: 2027-01-01T19:14:21Z

---

From AD-477 (2027-01-01), changes to what this task marks; no eval was run on the new text:
- PRIOR-ACC-002 is deferred (AD-586), so do not mark it. Its rule against inventing or borrowing a value is now PRIOR-ACC-026, cited by settings-required-missing: mark that one once the case passes.
- PRIOR-SRC-010 also requires the whole GitHub search section of sources.md in the prompt of a subagent that will search GitHub. No grader checks that clause: add it to settings-canary's subagent-prompt-rules.md, or check it in the kept trace.
- settings-required-missing and settings-canary no longer use libraries.io, so earlier results do not cover their current graders and fixtures.

---
<!-- COMMENTS:END -->
