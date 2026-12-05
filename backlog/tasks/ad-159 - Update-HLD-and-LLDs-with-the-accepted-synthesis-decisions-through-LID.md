---
id: AD-159
title: Update HLD and LLDs with the accepted synthesis decisions through LID
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
  - surfaced
milestone: m-6
dependencies:
  - AD-140
  - AD-141
  - AD-142
references:
  - docs/high-level-design.md:42
  - docs/high-level-design.md:58-62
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
Once the developer rules on the synthesis decisions, cascade them through the arrow: define 'review waves until convergence' (HLD line 42) as the loop in docs/decisions/review-wave-stopping.md (already linked from Key Design Decisions), check that line 42 matches docs/decisions/enforcement-model.md (the AD-142 ruling replaced 'a small state machine' there with 'checks of the result'; protected state plus checks of the result enforce the process), update the planned-components list (review-wave orchestration, path-scoped rules, commit lint) and name long-run maintainability and transfer to other models as open limits. From AD-141 (docs/decisions/test-first.md, already linked from Key Design Decisions): add the result checks for test properties (AD-181, AD-182, AD-190) and the testable-design procedure (AD-185) to the planned components, and make line 42 say that test properties are checked on the result while order stays a prose default. From AD-143 and AD-157 (docs/decisions/settings-tiers.md, docs/decisions/commit-autonomy.md): add the sandbox baseline with its SessionStart settings check (AD-160), the rung policy file (AD-191) and sealed commit messages (AD-192) to the planned components. Each change goes through LID's stops. Done when the HLD and affected LLDs match the rulings and `mise run check` passes.

**Why it matters:** Keeps the arrow of intent consistent with the chosen process.

**Why an agent:** docs edits through LID once the rulings exist; the developer reviews at each stop
<!-- SECTION:DESCRIPTION:END -->
