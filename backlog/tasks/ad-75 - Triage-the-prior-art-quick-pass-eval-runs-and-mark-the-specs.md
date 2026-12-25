---
id: AD-75
title: Triage the prior-art quick-pass eval runs and mark the specs
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-24T03:53:19Z'
labels:
  - spec
milestone: m-3
dependencies:
  - AD-74
references:
  - docs/intent/prior-art-search/prior-art-search-specs.md:42-53
  - docs/intent/prior-art-search/prior-art-search-specs.md:246-249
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
Triage the pasted output of the quick-pass cases, trace each failure to the skill, grader or case, fix the skill or grader as needed, append the review-log row and update `evals/prior-art-search/latest-results.md`. Mark PRIOR-EFF-005, PRIOR-EFF-008, PRIOR-SRCH-017, PRIOR-SRCH-022, PRIOR-LIC-007, PRIOR-LIC-009, PRIOR-LIC-010 and PRIOR-RPT-003 `[x]` once they pass.

**Why it matters:** Closes the spec gaps and fixes whatever the runs expose.

**Why an agent:** triage of pasted output and doc updates are agent work
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23: runs triaged (review log 2026-12-23-prior-art-search.md, Evals 20-24); no spec marked. Real failures: no switch to the full method, uses not checked per candidate, incomplete ledgers. quick-pass-small-library asks for adopt or build on from a quick pass, but its two likeliest libraries both meet the hard criteria, which the skill says must switch up: settle which the case wants.

2026-12-23 (AD-400): the repair for "no switch to the full method" is AD-545's, so don't change the switch rule here. Settle the quick-pass-small-library question above before AD-545 measures its change: a switch step that works would change what that case does.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code
created: 2026-12-05T05:34:08Z

---

AD-47 and AD-46 (2026-12-05) changed cases this task covers. quick-pass-gap now also grades PRIOR-EFF-009 and PRIOR-CLS-015 (the near-fit test in a quick pass), and quick-pass-small-extension grades PRIOR-RPT-015 when a run builds on a near-fit. shared-config-full's outcome grader now grades PRIOR-CLS-007 and PRIOR-CLS-008 as reopened (verification by class of near-fits; a custom piece of any size) and PRIOR-CLS-021, and lock-refresh-full has a new grader, extending.md, for the gap comparison (PRIOR-CLS-034, -036, -037, -038, PRIOR-RPT-014) and for the rules that arise only in particular searches or on a live forge. Both online cases also check that nothing is written to a candidate's project (PRIOR-CLS-033). So this task also marks PRIOR-EFF-009 `[x]` once quick-pass-gap passes, and PRIOR-RPT-015 once a quick-pass-small-extension run builds on a near-fit and passes near-fit-report.md. If no run met PRIOR-RPT-015's condition, record a task that cites it before closing this one, since an open spec needs a task. (PRIOR-CLS-015 is marked by AD-424, whose near-fits case stages it.)

---
<!-- COMMENTS:END -->
