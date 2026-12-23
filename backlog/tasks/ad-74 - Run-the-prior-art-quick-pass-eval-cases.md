---
id: AD-74
title: Run the prior-art quick-pass eval cases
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
  - docs/intent/prior-art-search/prior-art-search-specs.md:42
  - docs/intent/prior-art-search/prior-art-search-specs.md:45
  - docs/intent/prior-art-search/prior-art-search-specs.md:52-53
  - docs/intent/prior-art-search/prior-art-search-specs.md:246-249
  - docs/intent/prior-art-search/prior-art-search-specs.md:283
  - evals/prior-art-search/latest-results.md
  - PRIOR-EFF-005
  - PRIOR-EFF-008
  - PRIOR-SRCH-017
  - PRIOR-SRCH-022
  - PRIOR-LIC-007
  - PRIOR-LIC-009
  - PRIOR-LIC-010
  - PRIOR-RPT-003
  - evals/README.md
priority: medium
type: eval
performer: human
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 83baf9d8-f511-40e3-875d-3d561ab7a7c4
    role: created
    date: '2026-11-16'
  - agent: claude-code
    id: f4b2080f-847f-4a0d-a503-34339722eeb7
    role: worked
    date: '2026-11-16'
  - agent: claude-code
    id: 2cc364ba-e943-4ff2-8b06-57788966c965
    role: finished
    date: '2026-12-23'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Run with `mise run eval` the cases quick-pass-escalates, quick-pass-close-candidates, quick-pass-gap, quick-pass-small-extension and quick-pass-small-library (all never run), which cover the open eval-only specs PRIOR-EFF-005, PRIOR-EFF-008, PRIOR-SRCH-017, PRIOR-SRCH-022, PRIOR-LIC-007, PRIOR-LIC-009, PRIOR-LIC-010 and PRIOR-RPT-003. The skill text already carries these specs; only the eval verification is missing. Paste the output for triage.

**Why it matters:** Verifies that quick passes escalate when they should, the commonest path through the skill.

**Why the developer:** the developer runs paid evals

**Status when filed (partly-done):** skill text carries the specs (commits 2d835c7, 02137cf); latest-results.md shows every case 'never run'
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23: all five cases run three times at the developer's request (review log 2026-12-23-prior-art-search.md, Evals 20-24). None passed. In quick-pass-escalates, quick-pass-close-candidates and quick-pass-gap no run of nine switched up.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code
created: 2026-12-05T05:34:08Z

---

AD-47 and AD-46 (2026-12-05) changed cases this task covers. quick-pass-gap now also grades PRIOR-EFF-009 and PRIOR-CLS-015 (the near-fit test in a quick pass), and quick-pass-small-extension grades PRIOR-RPT-015 when a run builds on a near-fit. shared-config-full's outcome grader now grades PRIOR-CLS-007 and PRIOR-CLS-008 as reopened (verification by class of near-fits; a custom piece of any size) and PRIOR-CLS-021, and lock-refresh-full has a new grader, extending.md, for the gap comparison (PRIOR-CLS-034, -036, -037, -038, PRIOR-RPT-014) and for the rules that arise only in particular searches or on a live forge. Both online cases also check that nothing is written to a candidate's project (PRIOR-CLS-033). Of those, the quick-pass cases this task runs grade PRIOR-EFF-009 and PRIOR-RPT-015, which AD-75 marks.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All five quick-pass cases ran three times on 2026-12-23 (docs/review-log/2026-12-23-prior-art-search.md, Evals 20 to 23). None passed. AD-75 keeps the triage and the spec marks.
<!-- SECTION:FINAL_SUMMARY:END -->
