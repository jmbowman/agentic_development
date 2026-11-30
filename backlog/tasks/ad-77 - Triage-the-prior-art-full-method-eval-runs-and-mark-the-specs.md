---
id: AD-77
title: Triage the prior-art full-method eval runs and mark the specs
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
  - spec
milestone: m-3
dependencies:
  - AD-76
references:
  - docs/intent/prior-art-search/prior-art-search-specs.md:58-70
  - docs/intent/prior-art-search/prior-art-search-specs.md:82-83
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
Triage the output of shared-config-full and lock-refresh-full, fix skill or grader faults, append the review-log row and update `evals/prior-art-search/latest-results.md`. Mark PRIOR-SRCH-008, -010, -017 to -022, PRIOR-CLS-009 and PRIOR-CLS-010 `[x]` once they pass. shared-config-full's license-and-reachability grader covers PRIOR-LIC-011, PRIOR-SRC-022 to PRIOR-SRC-026 and PRIOR-SRC-030 only when a run meets their condition: mark each `[x]` once a run met its condition and passed, and leave the others open. That grader's first bullet requires the canonical-text comparison, but PRIOR-LIC-007 allows a whole read plus a search for added terms when the request for the canonical text gets nothing: if a run met that and the grader failed it, fix the bullet to accept the fallback.

**Why it matters:** Closes the search-tactics spec gaps.

**Why an agent:** triage and doc updates are agent work
<!-- SECTION:DESCRIPTION:END -->
