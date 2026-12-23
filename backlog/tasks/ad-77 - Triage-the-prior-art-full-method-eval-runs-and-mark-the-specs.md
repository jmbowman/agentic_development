---
id: AD-77
title: Triage the prior-art full-method eval runs and mark the specs
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-23T07:03:47Z'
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

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23: runs triaged (review log 2026-12-23-prior-art-search.md, Evals 20-24); no spec marked. shared-config-full ran no GitHub search and called the route unavailable. In lock-refresh-full, consider whether the outcome grader should still require the aquaproj workflow now that jdx/renovate-config ships mise-lock.yml.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code
created: 2026-12-05T05:34:09Z

---

AD-47 and AD-46 (2026-12-05) changed cases this task covers. quick-pass-gap now also grades PRIOR-EFF-009 and PRIOR-CLS-015 (the near-fit test in a quick pass), and quick-pass-small-extension grades PRIOR-RPT-015 when a run builds on a near-fit. shared-config-full's outcome grader now grades PRIOR-CLS-007 and PRIOR-CLS-008 as reopened (verification by class of near-fits; a custom piece of any size) and PRIOR-CLS-021, and lock-refresh-full has a new grader, extending.md, for the gap comparison (PRIOR-CLS-034, -036, -037, -038, PRIOR-RPT-014) and for the rules that arise only in particular searches or on a live forge. Both online cases also check that nothing is written to a candidate's project (PRIOR-CLS-033). So this task also marks `[x]`: PRIOR-CLS-007 and PRIOR-CLS-008 once shared-config-full's outcome grader passes; and each of the rules that only a particular search or a live forge exercises, once a run met its condition and passed extending.md: PRIOR-CLS-025, PRIOR-CLS-026, PRIOR-CLS-031, PRIOR-CLS-032, PRIOR-CLS-039, PRIOR-CLS-044, PRIOR-CLS-047, PRIOR-CLS-048 and PRIOR-CLS-049. For each of those that no run met, record a task that cites it before closing this one, since an open spec needs a task. The other new specs (PRIOR-CLS-021, PRIOR-CLS-033, PRIOR-CLS-034 to PRIOR-CLS-038, PRIOR-CLS-040 to PRIOR-CLS-043, PRIOR-CLS-053, PRIOR-CLS-054, PRIOR-RPT-014) are also graded offline and are marked by AD-424; a live-forge run that fails one of them here reopens it.

---
<!-- COMMENTS:END -->
