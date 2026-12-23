---
id: AD-84
title: Triage the prior-art source-reading eval runs and mark the specs
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-23T07:03:48Z'
labels:
  - spec
milestone: m-3
dependencies:
  - AD-83
references:
  - docs/intent/prior-art-search/prior-art-search-specs.md:252-269
  - docs/review-log/README.md
priority: medium
type: review
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Triage the output of offline-local-candidates, snippet-reads, links-in-report and privacy-public, fix faults, append the review-log row, update latest-results, and mark PRIOR-SRC-007, -011 to -014, -016, PRIOR-CLS-013, -014, PRIOR-LIC-007, -008, PRIOR-RPT-008 and -009 `[x]` once they pass. PRIOR-SRC-010 (subagent prompt rules) is checked via settings-canary.

**Why it matters:** Closes the read-depth and lookalike spec gaps.

**Why an agent:** triage and doc updates are agent work
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23: triaged (review log 2026-12-23-prior-art-search.md, Evals 20-24); no spec marked. Real failures: partial or pattern-only reads recorded as full, local folders as link targets, no note saved in privacy-public. offline-local-candidates with its repaired fixture (Evals 25): right base in all three runs, but none flagged tokenmask as a possible copy or cited the listing behind the no-license finding.
<!-- SECTION:NOTES:END -->
