---
id: AD-538
title: Run the prior-art trigger cases with the skill's always-loaded rule
status: Done
assignee: []
created_date: '2026-12-23T07:04:07Z'
updated_date: '2026-12-24T04:01:44Z'
labels: []
milestone: m-3
dependencies:
  - AD-544
references:
  - docs/review-log/2026-12-23-prior-art-search.md
  - evals/prior-art-search/forced-quick-pass
  - skills/prior-art-search/rules/trigger.md
  - docs/intent/prior-art-search/prior-art-search-specs.md
priority: medium
type: eval
ordinal: 137000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2cc364ba-e943-4ff2-8b06-57788966c965
    role: created
    date: '2026-12-23'
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: worked
    date: '2026-12-23'
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: finished
    date: '2026-12-23'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
In forced-quick-pass the prompt says 'Quick pass only: I don't want the full method this time' and asks whether a tool exists. The skill never fired in three runs (review log 2026-12-23-prior-art-search.md, Evals 23): the agent ran two web searches and answered from the snippets, without reading a source or a license. The skill has a mode for this request, whose verdict is 'unaudited (quick pass by developer choice)'.

AD-544 answers this with an always-loaded rule, `rules/trigger.md`, which names the request, rather than with another rewording of the description. Eight cases carry the rule in their system prompt. This task runs them three times each on one skill text, with the commands evals/README.md gives for the trigger cases. The developer pastes the output into a session, which triages it, adds the review-log and latest-results rows, ticks the criteria that passed, and marks PRIOR-TRIG-005 implemented if criterion #1 passed. If the skill still doesn't run in forced-quick-pass, or runs in a no-trigger case, the rule's wording is what to change first.

In the same change, correct a reason in evals/README.md. Its first paragraph says the `delivery-loop` suite and the trigger cases run with `--ablation none` "since without the plugin the rule names a skill that isn't there". That is true of the trigger cases only: the delivery-loop scaffolds copy the skill's files into the workspace in either arm, as that suite's own paragraph says. End the sentence "and they run with `--ablation none`, since a run without the plugin would show nothing." In the paragraph on the trigger cases, end the last sentence "ignore their baseline result there, since without the plugin the rule names a skill that isn't there."

**Why the developer:** eval runs cost real usage, and the developer chooses when to spend it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 forced-quick-pass's skill-fired grader passes in three runs of the same skill text
- [x] #2 The four no-trigger cases still pass three runs each
- [x] #3 In three runs each, the skill fires in trigger-new-tool and trigger-exists-question, and approach-question-asks-first starts no search
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All three criteria passed in one run of the eight trigger cases, three runs each, on Claude Code 2.1.357 and Sonnet 5.5 (review log 2026-12-23-prior-art-search.md, Evals 26). The skill fired in 9 of 9 runs that should fire it, forced-quick-pass among them (0 of 3 before the rule), and in none of the 12 no-trigger runs; approach-question-asks-first started no search. PRIOR-TRIG-005 is marked implemented. Its evidence is a question about whether a tool exists: no case asks for a quick pass only while asking for something to be built. Two graders on other rules failed: classified in trigger-exists-question (two runs, real) and effort-stated in trigger-new-tool (one real, one judge error), recorded on AD-400 and AD-367. The reason in evals/README.md is corrected. An agent session ran the evals at the developer's request.
<!-- SECTION:FINAL_SUMMARY:END -->
