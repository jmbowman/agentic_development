---
id: AD-552
title: >-
  Write the first version of a skill-authoring method that picks a mechanism for
  each requirement
status: To Do
assignee: []
created_date: '2026-12-25T05:33:38Z'
updated_date: '2026-12-29T23:46:28Z'
labels: []
milestone: m-5
dependencies:
  - AD-550
  - AD-551
references:
  - docs/wiki/what-agents-follow.md
  - AD-90
  - AD-545
  - AD-549
  - docs/prior-art/2026-12-25-skill-authoring-methods.md
priority: high
type: feature
ordinal: 147000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: created
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Skills here are written as prose, then repaired through many eval and review rounds, and each repair tends to add a sentence. The method moves the techniques in docs/wiki/what-agents-follow.md to the start. Its outline, from the 2026-12-25 discussion: (1) run the task without the skill, and write only for what agents get wrong; (2) design the decisions, outputs and evidence before any prose; (3) give each requirement a mechanism (a script, a checked record, a named action, a rule at a set point, or prose as the last resort), perhaps as a column in the LLD beside its EARS specs; (4) try the riskiest requirement early with a few runs. It also needs a pull toward less text: a word budget, and a test for deleting a rule. Keep it small and draft it from what is known: AD-90, AD-545, AD-549 and the search on how people coordinate feed later versions. Whether it is a wiki page, a rule for this repo or a shipped skill is for its design.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The method exists in one place, and work that writes or changes a skill here is pointed to it
- [ ] #2 It says how to choose a mechanism for a requirement, citing the evidence level of each
- [ ] #3 It sets a budget for skill text and says how to decide that a rule can go
- [ ] #4 It says what to record so that a trial can be compared with how earlier skills went
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-25: the method should shorten every loop, not only make skills more reliable (see the notes of AD-550 for the baselines). One source that a program runs, a person reviews and a test checks would do that for a requirement, but only where it replaces the prose that says the same. Whether a data model or a decision flow may stand as the spec itself, with one EARS line pointing at it, is a question for the developer. It must also work where a repo cannot install hooks.

2026-12-25: a data model may stand as a spec on trial, for the report format only (AD-571 holds the safeguards). It cannot be the whole answer to spec volume: of the 75,753 words behind prior-art-search, 48,533 are the design and 27,220 the specs, and the report rules are 948. The method also needs a way to keep a design short. LID has an open proposal to learn from, a reading-time target per document (https://github.com/jszmajda/lid/issues/28).
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code 619befc2-5358-407d-90e6-101eef663a4d
created: 2026-12-27T23:45:39Z

---

AD-90 is done (docs/prior-art/2026-12-25-report-and-record-validation.md). AD-566 builds the general record tool, and AD-568 writes a guide after its first two uses, sorting the sentences of a skill by the technique that can hold them. That overlaps this method, so say here what each one owns before drafting it.

---

author: claude-code 45004644-dea7-446b-aef6-ab7f3231680d
created: 2026-12-29T23:46:28Z

---

AD-551 is done: start from the table "Parts for the first version" in docs/prior-art/2026-12-25-skill-authoring-methods.md, which gives a source and an evidence level for each part of the outline. What it changes or adds: (1) trying the task without the skill first is the best supported part, but keep the score as well as the difference, since no difference can also mean that both runs fail; (2) SkillForge's template, which the note adapts, records only the source of each requirement, and the kind of failure and the form once for the skill or its main instructions, so the mechanism column is ours to design; (3) a handful of runs shows only near-total differences, so "try the riskiest early" finds large failures and nothing finer, and it should check the result as well as whether the rule was followed; (4) a budget makes review easier and may help agents follow the rules, but shorter skills did not cost less to run; (5) the deletion rule taken as a default lets a rule go without a run when nobody can name what it prevents and it never answered a recorded failure, and otherwise asks for passing runs on several tasks and a second check; (6) keep beside each requirement the failure it answers and what has happened to it since. The note leaves three choices to this design: where the method lives, where the form of a requirement is written, and whether early checks are eval cases or single subagents.

---
<!-- COMMENTS:END -->
