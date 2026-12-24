---
id: AD-114
title: >-
  Route session-wrap-up lessons through the form ladder: check, rule, then
  lesson
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-23T07:11:31Z'
labels:
  - prior-art
milestone: m-4
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#14.
    Learning capture
  - skills/session-wrap-up/references/routing.md
  - docs/wiki/success-stories/README.md
  - docs/prior-art/2026-12-14-prose-rule-enforcement.md
  - docs/prior-art/2026-12-14-prose-rule-inventory.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Borrow Compound Engineering's ladder into the session-wrap-up skill as its routing rule: capture a lesson first as a check proven to fail on the defect's shape (with a must-reject fixture), then as a path-scoped rule written as a negative constraint, and only then as a written lesson that passes a counterfactual bar ('would this have changed what was done?'). Keep the approval step and record the reason with any reverted or rejected approach. Done when routing.md and the LLD/specs reflect it and evals cover it.

**Why it matters:** Recurring review findings become checks and leave the review wave.

**Why an agent:** skill change through LID with evals
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23 (AD-412): the search note docs/prior-art/2026-12-14-prose-rule-enforcement.md found no tool that turns recurring mistakes into checks well enough to adopt, and adds to this ladder: retire a check that stops firing, with per-rule verdicts recorded (tripwires); prove a check fails on the real mistake before keeping it (Flinch); try homes in order, a check on the action, a test, a skill, instructions, a reference (The Lessons Loop); and gate a kept rule on held-out evidence, since a rule written from one incident rarely covers the next kind (Evaluating Process Rules; Auditing Coding-Agent Rule Updates). First candidates from docs/process-lessons.md, each a rule an agent follows at a known moment: mark a spec [x] from an eval run only when the run reached its condition (:32, none or judge); run a skill's evals before its slice is committed (:17, result in part); count a slices specs after the coverage review and re-cut past about 40 (:7, result); grep the HLD for its summary of the component at the HLD check (:10, none); keep a scratch repo for an instruction-loading test under tmp/ and confirm loading from the debug log (:13, advisory hook); carry an exception to every spec it overrides (:41, none).
<!-- SECTION:NOTES:END -->
