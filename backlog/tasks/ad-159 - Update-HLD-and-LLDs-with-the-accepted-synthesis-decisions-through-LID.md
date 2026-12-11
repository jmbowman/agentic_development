---
id: AD-159
title: Update HLD and LLDs with the accepted synthesis decisions through LID
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-10T13:12:45Z'
labels:
  - surfaced
milestone: m-6
dependencies:
  - AD-140
  - AD-141
  - AD-142
  - AD-372
references:
  - docs/high-level-design.md:85-87
  - docs/decisions/process-component.md
  - docs/prior-art/2026-11-10-agentic-development-process-synthesis.md
  - docs/decisions/test-first.md
priority: medium
type: docs
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Cascade the remaining synthesis rulings through the arrow: update the HLD's planned-components entries for path-scoped rules and commit lint, and name long-run maintainability and transfer to other models as open limits. Each change goes through LID's stops. Done when the HLD and affected LLDs match the rulings and `mise run check` passes.

The process items this task once held went to the slice that recorded AD-372's ruling (docs/decisions/process-component.md): the HLD's Process guardrails section now defines review waves until convergence by docs/decisions/review-wave-stopping.md, matches docs/decisions/enforcement-model.md, says that test properties are checked on the result while order stays a prose default (docs/decisions/test-first.md), and places review-wave orchestration, the test-property checks and the gate and rung components (AD-160, AD-191, AD-192) as leaves of the `delivery-process` sub-HLD. The testable-design procedure (AD-185) stays this repo's rule while on trial. AD-190 stays with the LID traceability tooling (AD-156, AD-189), and the test-evidence leaf reads its result.

**Why it matters:** Keeps the arrow of intent consistent with the chosen process.

**Why an agent:** docs edits through LID once the rulings exist; the developer reviews at each stop
<!-- SECTION:DESCRIPTION:END -->
