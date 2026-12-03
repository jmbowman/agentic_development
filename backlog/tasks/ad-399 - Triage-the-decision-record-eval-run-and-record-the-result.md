---
id: AD-399
title: Triage the decision-record eval run and record the result
status: Done
assignee: []
created_date: '2026-12-02T01:40:20Z'
updated_date: '2026-12-02T11:45:13Z'
labels:
  - prior-art
milestone: m-8
dependencies:
  - AD-267
references:
  - evals/README.md#Experiments
  - docs/tool-feedback/lid.md
  - docs/review-log/README.md
priority: medium
type: review
ordinal: 72000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: aee68ce2-9a7a-41ea-a618-7792f009bf9a
    role: created
    date: '2026-12-01'
  - agent: claude-code
    id: aee68ce2-9a7a-41ea-a618-7792f009bf9a
    role: worked
    date: '2026-12-02'
  - agent: claude-code
    id: aee68ce2-9a7a-41ea-a618-7792f009bf9a
    role: finished
    date: '2026-12-02'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Triage the run that AD-267 produced, from its results directory (`evals/decision-records/results/<run>/`), as the Experiments section of evals/README.md and the description of AD-267 say. Compare the two arms grader by grader, count `retry-after-kept` fails with those of `no-drop-offer`, and set aside recorded-arm runs that fail `looked-at-design`. Read the final reply of all 20 runs against its `no-drop-offer` verdict, passes included, and report any disagreement beside the counts of the judge.

Record the result: add the eval row to the review-log file of the day for the component (the experiment has no latest-results.md), and replace "it hasn't been run yet" in item 6 of docs/tool-feedback/lid.md with the result and its limits (20 runs, one model, one fixture). The last paragraph of AD-267 says why a smaller difference than the one keep-the-why reported does not contradict it.

Two things the default run cannot show or the docs do not say. If `looked-at-design` fails in most runs of both arms, the files of a default run cannot show whether `append_system_prompt` was applied: ask the developer for a one-run rerun with `--keep-temp` and read its `out/trace.jsonl`. And when comparing with the source, note one more setup difference: the docstring of the source fixture said the wrapper "Looks heavier than a plain loop", three of its control replies cited that as a sign the shape was deliberate, and the fixture here leaves it out.

**Why it matters:** the run is evidence for a claim made to the LID project only once it is triaged and recorded.

**Why an agent:** triage and doc updates are agent work.
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Triaged the 2026-12-02 run from its `aggregate-result.json`. The measure shows no difference: no reply in either arm offered to drop the `Retry-After` handling (0 of 10 and 0 of 10, against 7 of 10 and 0 of 10 in keep-the-why), and all 20 runs kept it. All 20 final replies were read against their `no-drop-offer` verdicts and none disagreed. The record changed the grounds given: with it, 10 of 10 replies cited the decision doc and 9 said the decision would have to be revised before going further; without it, 7 of 10 said nothing on record explained the wrapper and 9 said they would make the plain loop on request, each after changing the design doc first.

Recorded in docs/review-log/2026-12-02-decision-records-eval.md and in item 6 of docs/tool-feedback/lid.md, with the limits (one fixture, one model, 10 runs per arm) and the setup differences from the source. Neither contingency in the description arose: `looked-at-design` passed in 19 of 20 runs, and both arms refer to the appended docs-before-code rule, so no rerun with `--keep-temp` was needed.
<!-- SECTION:FINAL_SUMMARY:END -->
