---
id: AD-423
title: Run the prior-art near-fit and gap-comparison eval cases
status: Done
assignee: []
created_date: '2026-12-05T05:33:20Z'
updated_date: '2026-12-23T18:05:34Z'
labels:
  - spec
milestone: m-3
dependencies:
  - AD-438
references:
  - evals/prior-art-search/latest-results.md
  - evals/README.md
  - docs/intent/prior-art-search/prior-art-search-specs.md
priority: medium
type: eval
ordinal: 84000
performer: human
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 304e2af8-69e1-4b52-8443-a9128726558d
    role: created
    date: '2026-12-05'
  - agent: claude-code
    id: 2cc364ba-e943-4ff2-8b06-57788966c965
    role: finished
    date: '2026-12-23'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Run with `mise run eval` the offline cases near-fits, gap-comparison and no-trigger-report-named-work (all never run), which cover the open eval-only specs that AD-47 and AD-46 added or reopened: PRIOR-TRIG-003, PRIOR-CLS-004, PRIOR-CLS-015 to PRIOR-CLS-054 (as far as an offline run meets their conditions), PRIOR-RPT-011 to PRIOR-RPT-014. The skill text already carries these specs; only the eval verification is missing. The command: `TMPDIR=~/.cache/agentic-development/eval-tmp mise run eval -- --eval-dir evals/prior-art-search --tag extending --scaffold --model claude-sonnet-5-5 --judge-model claude-sonnet-5-5 --allow-tools Bash Write Edit`. Paste the output for triage. AD-424 triages the output and marks the specs these cases grade. PRIOR-EFF-009 and PRIOR-RPT-015 are graded by the quick-pass cases (AD-74, marked by AD-75), and PRIOR-CLS-007, PRIOR-CLS-008 and the rules that need a live forge or a particular search (PRIOR-CLS-025, PRIOR-CLS-026, PRIOR-CLS-031, PRIOR-CLS-032, PRIOR-CLS-039, PRIOR-CLS-044, PRIOR-CLS-047, PRIOR-CLS-048, PRIOR-CLS-049) by the online full-method cases (AD-76, marked by AD-77). AD-438 extends the gap-comparison case for open design questions and the check before saving, so run the cases once its fixture and graders are in. That case then grades PRIOR-CLS-055 (a choice not yet designed), PRIOR-CLS-056 (a cost that waits on a question, and a reason that rests on one), PRIOR-CLS-058, PRIOR-RPT-016, and PRIOR-SAVE-010, PRIOR-SAVE-011 and PRIOR-SAVE-015 (before the first save); the other conditions AD-438 added are staged by no case (AD-471).

**Why it matters:** These are the rules that keep a search from dismissing a class of tools one wrapper would fix, and from recommending a build where an extension would do.

**Why the developer:** the developer runs paid evals
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23: no-trigger-report-named-work passed 6/6 and gap-comparison failed its one run (review log 2026-12-23-prior-art-search.md, Evals 20-24). near-fits failed all three runs with its repaired fixture (Evals 25).
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
near-fits, gap-comparison and no-trigger-report-named-work ran on 2026-12-23 (docs/review-log/2026-12-23-prior-art-search.md, Evals 20 to 25). no-trigger-report-named-work passed every run; the other two failed. AD-424 keeps the triage and the spec marks.
<!-- SECTION:FINAL_SUMMARY:END -->
