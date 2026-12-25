---
id: AD-544
title: >-
  Give skills that must run at a certain point an always-loaded rule, starting
  with prior-art-search
status: Done
assignee: []
created_date: '2026-12-24T02:43:37Z'
updated_date: '2026-12-24T04:01:44Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/high-level-design.md
  - docs/decisions/process-component.md
  - docs/prior-art/2026-12-06-shared-guidance-delivery.md
  - AD-538
priority: high
type: feature
ordinal: 142000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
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
A skill that has to run at a certain point in the work is reached today only through its description, and that is unreliable: in the evals of 2026-12-22 and 2026-12-23 prior-art-search never fired in three runs of forced-quick-pass, nor in nine runs of three other cases until its description was reworded, and that description is now at 1004 of its 1024 characters. The papers behind the shared-guidance prior-art note report the same (optional loading is unreliable, and a pointer works best as a directive at a named step). HLD tenet 9 and the "Process guidance ships as one skill" decision apply this to delivery-loop only. Widen the tenet so that such a skill gets an always-loaded rule naming its point, with the description as a fallback, and give prior-art-search one. It is wanted before the next release tag, so that the template layers and the projects made from them start from it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 HLD tenet 9 says that a skill that must run at a certain point gets an always-loaded rule naming that point, and that its description is only a fallback
- [x] #2 A session in this repo loads a prior-art-search rule at launch, and the layout tests fail when it would not
- [x] #3 The design records, for session-wrap-up and for task-tracker, whether each needs a rule and why
- [x] #4 The prior-art-search trigger cases run with the rule in context, and a test fails when the copy they carry drifts from the shipped rule
- [x] #5 AD-538 and the copier-python outbox draft that loads the delivery-loop core match the new design
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
HLD tenet 9 now says that a skill that must run at a certain point gets an always-loaded rule naming that point, with its description as a fallback. A new key design decision records why, and why session-wrap-up and task-tracker have no rule. prior-art-search ships skills/prior-art-search/rules/trigger.md, which this repo loads through .claude/rules/prior-art-search. The repo-setup tests check such a link for every skill that ships rules, and any dangling link. The eight trigger cases append the rule word for word, share the trigger tag and have a run command without the baseline arm in evals/README.md. AD-538, AD-437, AD-496, AD-514 and two copier-python drafts match the design.

Verified: mise run check passes, a headless session (Claude Code 2.1.357) listed the rule among the files it loaded at launch, and the trigger cases pass their trigger graders with the rule (AD-538, Evals 26). Risk: no eval covers a quick-pass-only request to build something.
<!-- SECTION:FINAL_SUMMARY:END -->
