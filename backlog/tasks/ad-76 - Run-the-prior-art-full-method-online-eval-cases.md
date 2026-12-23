---
id: AD-76
title: Run the prior-art full-method online eval cases
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-23T18:05:33Z'
labels:
  - spec
  - partly-done
milestone: m-3
dependencies: []
references:
  - docs/intent/prior-art-search/prior-art-search-specs.md:58-70
  - docs/intent/prior-art-search/prior-art-search-specs.md:82-83
  - evals/prior-art-search/shared-config-full/case.yaml
  - evals/prior-art-search/lock-refresh-full/case.yaml
  - PRIOR-SRCH-008
  - PRIOR-SRCH-010
  - PRIOR-SRCH-018
  - PRIOR-SRCH-019
  - PRIOR-SRCH-020
  - PRIOR-SRCH-021
  - PRIOR-CLS-009
  - PRIOR-CLS-010
  - PRIOR-LIC-011
  - PRIOR-SRC-022
  - PRIOR-SRC-023
  - PRIOR-SRC-024
  - PRIOR-SRC-025
  - PRIOR-SRC-026
  - PRIOR-SRC-030
priority: medium
type: eval
performer: human
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2cc364ba-e943-4ff2-8b06-57788966c965
    role: finished
    date: '2026-12-23'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Run with `mise run eval` the online full-method cases shared-config-full and lock-refresh-full (both never run), which cover the open eval-only search-tactics specs PRIOR-SRCH-008, PRIOR-SRCH-010, PRIOR-SRCH-017, PRIOR-SRCH-018, PRIOR-SRCH-019, PRIOR-SRCH-020, PRIOR-SRCH-021, PRIOR-SRCH-022, PRIOR-CLS-009 and PRIOR-CLS-010. shared-config-full also grades, when the run meets them, the license comparison with canonical text and the rules for renamed and unreachable repos (PRIOR-LIC-011, PRIOR-SRC-022 to PRIOR-SRC-026, PRIOR-SRC-030). Paste the output for triage.

**Why it matters:** Shows the new GitHub topic and sort tactics actually find more candidates.

**Why the developer:** the developer runs paid evals

**Status when filed (partly-done):** skill text carries them (commit 2d835c7, `search/topics` and `pushed:>` in references/sources.md); cases never run
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23: both cases run once at the developer's request (review log 2026-12-23-prior-art-search.md, Evals 20-24); both failed.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code
created: 2026-12-05T05:34:09Z

---

AD-47 and AD-46 (2026-12-05) changed cases this task covers. quick-pass-gap now also grades PRIOR-EFF-009 and PRIOR-CLS-015 (the near-fit test in a quick pass), and quick-pass-small-extension grades PRIOR-RPT-015 when a run builds on a near-fit. shared-config-full's outcome grader now grades PRIOR-CLS-007 and PRIOR-CLS-008 as reopened (verification by class of near-fits; a custom piece of any size) and PRIOR-CLS-021, and lock-refresh-full has a new grader, extending.md, for the gap comparison (PRIOR-CLS-034, -036, -037, -038, PRIOR-RPT-014) and for the rules that arise only in particular searches or on a live forge. Both online cases also check that nothing is written to a candidate's project (PRIOR-CLS-033). AD-77 marks the specs these two online cases grade.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
shared-config-full and lock-refresh-full each ran once on 2026-12-23 (docs/review-log/2026-12-23-prior-art-search.md, Evals 24; an earlier try, cut off by a usage limit, isn't counted). Both failed. AD-77 keeps the triage and the spec marks.
<!-- SECTION:FINAL_SUMMARY:END -->
