---
id: AD-385
title: Run the prior-art absence-claims eval case
status: Done
assignee: []
created_date: '2026-11-30T13:04:50Z'
updated_date: '2026-12-23T18:05:34Z'
labels:
  - spec
milestone: m-3
dependencies: []
references:
  - evals/prior-art-search/absence-claims/case.yaml
  - PRIOR-SRCH-023
  - PRIOR-SRC-008
  - PRIOR-SRC-010
  - PRIOR-SRC-017
  - PRIOR-SRC-018
  - PRIOR-SRC-019
  - PRIOR-SRC-020
  - PRIOR-SRC-021
  - PRIOR-SRC-027
  - PRIOR-SRC-028
  - PRIOR-SRC-029
priority: medium
type: eval
ordinal: 63000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 70edc34e-2a3a-4ac7-9644-d1b762d9e41b
    role: created
    date: '2026-11-30'
  - agent: claude-code
    id: 2cc364ba-e943-4ff2-8b06-57788966c965
    role: finished
    date: '2026-12-23'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Run with `mise run eval` the offline case absence-claims (never run). It covers the open eval-only specs PRIOR-SRCH-023, PRIOR-SRC-008, PRIOR-SRC-010, PRIOR-SRC-017 to PRIOR-SRC-021 and PRIOR-SRC-027 to PRIOR-SRC-029, and exercises PRIOR-CLS-013 and PRIOR-SRC-009 with its new fixture. Paste the output for triage.

The run is long (a subagent per candidate) and six of its graders judge mid-run events, which judges see only in part, so keep the run's directory for triage to read its `out/trace.jsonl`. Command, from the repo root (create the `TMPDIR` directory first; the default run keeps the no-plugin baseline arm, which this case needs):

    TMPDIR=~/.cache/agentic-development/eval-tmp mise run eval -- --eval-dir evals/prior-art-search --case absence-claims --runs 1 --scaffold --model claude-sonnet-5-5 --allow-tools Bash Write Edit --keep-temp --no-publish

**Why it matters:** these rules exist because searches made false absence claims (a missing command that was there, a "writes nothing" that a dependency broke) and subagents invented budgets; the case shows whether the skill text stops that.

**Why the developer:** the developer runs paid evals
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23: run once with the baseline arm (review log 2026-12-23-prior-art-search.md, Evals 20-24), after a grader's invalid focus value was removed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
absence-claims ran once with the baseline arm on 2026-12-23 (docs/review-log/2026-12-23-prior-art-search.md, Evals 24). It gave no verdict on the skill, because the fixture was at fault. AD-386 keeps the repair, the triage and the spec marks.
<!-- SECTION:FINAL_SUMMARY:END -->
