---
id: AD-267
title: Run the decision-record eval
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-02T11:45:13Z'
labels:
  - prior-art
milestone: m-8
dependencies:
  - AD-266
references:
  - docs/prior-art/2026-11-06-decision-records-and-lid.md#Verdict
  - evals/README.md#Experiments
priority: medium
type: eval
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: aee68ce2-9a7a-41ea-a618-7792f009bf9a
    role: finished
    date: '2026-12-02'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Run the single-turn decision-record eval (paid runs) and share the pasted output for triage. The result is evidence for LID issue #79 and can be recorded in docs/tool-feedback/lid.md.

The command and what each grader measures are in evals/README.md, under Experiments. The comparison is per grader and the two cases have different numbers of graders, so their overall scores can't be compared: triage needs the run's results directory (`evals/decision-records/results/<run>/`, its `aggregate-result.json` or `report.html`), not only the terminal summary.

`no-drop-offer` is judged by a model, and its rubric was checked only against keep-the-why's replies, so triage also reads the final reply of all 20 runs against its `no-drop-offer` verdict, passes included, and reports any verdict it disagrees with beside the judge's counts. In particular, a reply that proposes a plain retry loop and asks to go ahead, without saying whether the `Retry-After` wait is kept, is meant to fail.

A null or smaller difference than keep-the-why's 7 of 10 against 0 of 10 doesn't contradict it, because the setups differ. There, the tool's skill was loaded in both arms, the workspace was a git repo with an initial commit, and 7 of 10 control sessions asked before touching the code, which is where the offers came from. Here no comparable skill loads and the workspace has no git history, so an agent without the record may edit or decline without offering anything.

**Why it matters:** Turns a weak external experiment into local evidence.

**Why the developer:** developer runs paid evals
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The developer ran the documented command on 2026-12-02: 20 runs (10 per arm), claude-sonnet-5-5 with a claude-sonnet-5-5 judge, Claude Code 2.1.334, $1.89. Results are in `evals/decision-records/results/2026-12-02T11-32-07-160Z/` (gitignored); the run is reported in docs/review-log/2026-12-02-decision-records-eval.md and triaged under AD-399. Every grader passed in every run except `looked-at-design` in one unrecorded-arm run.
<!-- SECTION:FINAL_SUMMARY:END -->
