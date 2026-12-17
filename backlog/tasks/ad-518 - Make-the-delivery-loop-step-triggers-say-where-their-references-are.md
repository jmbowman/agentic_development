---
id: AD-518
title: Make the delivery-loop step triggers say where their references are
status: To Do
assignee: []
created_date: '2026-12-17T05:37:42Z'
labels: []
milestone: m-6
dependencies: []
priority: medium
type: feature
ordinal: 115000
performer: agent
agent_tier: strong
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2f6e6c13-f3dd-4a31-a292-08afbdf2aeac
    role: created
    date: '2026-12-17'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Each line of the delivery-loop core's rules/steps.md says "read the `delivery-loop` skill's `references/<file>`" without saying where the skill's folder is. An agent that has the core but no path to it (the eval runs of AD-486 slice 2 before their cases named the core's path; another agent following the pointer line) recognises the step, fails to find the file and does the step without it: 8 of 10 runs of trigger-stops and trigger-review-log failed that way on 2026-12-17 (docs/review-log/2026-12-17-delivery-loop.md). Runs that loaded the skill with the Skill tool found the base folder and read the reference. Say in each trigger, or once in steps.md, where the references are (beside the core's rules/ folder; load the skill to find its folder), and what to do when the reference can't be found. Where the skill's folder is reachable only through a link (a repo that links an installed skill into `.claude/skills/`), searching doesn't help such an agent either: Glob doesn't look inside a linked folder, so a search for the reference finds nothing (4 of 5 runs of trigger-stops failed that way on 2026-12-17, with the skill linked into the seeded repo; the suite now copies it). Changes DLV-LOOP-TRIG-001's line form and its structure tests, so it is its own slice through the delivery-loop LLD.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each step trigger, or steps.md once for all of them, tells an agent without the core's path how to find the named reference
- [ ] #2 Scratch copies of the trigger-stops and trigger-review-log eval cases, with the appended core's `Contents of …` headers and the scaffold's `.claude/skills/delivery-loop` copy and `.claude/rules/delivery-loop` link removed, pass in a run; the suite's own cases keep both (DLV-LOOP-EVAL-003, -009)
<!-- AC:END -->
