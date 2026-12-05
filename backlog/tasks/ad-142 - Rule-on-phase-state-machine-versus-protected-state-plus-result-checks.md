---
id: AD-142
title: Rule on phase state machine versus protected state plus result checks
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-05T00:53:36Z'
labels:
  - open-question
milestone: m-6
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#Tensions
    and open questions for the developer
  - docs/high-level-design.md:42
  - docs/decisions/enforcement-model.md
priority: high
type: decision
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2fa720f4-077d-48bd-951c-cea33604fab4
    role: finished
    date: '2026-12-04'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Synthesis Decision 3 asks whether the HLD's planned 'small state machine' stays, or is replaced by sandbox-protected hook-written state plus checks of the result, with in-session hooks advisory and Probity dropped. The recommendation is sandbox baseline first, then result checks (stages 6, 8, 10, 12), revisiting a state machine only if the ledger shows skipped steps that result checks missed. This changes a planned HLD component, so it needs the developer's ruling.

**Why it matters:** Decides how much enforcement machinery every later slice needs.

**Why the developer:** changes a planned HLD component; needs developer ruling
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 2fa720f4-077d-48bd-951c-cea33604fab4
created: 2026-12-04T12:37:34Z

---

The developer is interested in Probity, or a mechanism like it, for enforcing other rules that live only as prose, though not for test order (docs/decisions/test-first.md). The recommendation here to drop Probity from the plan should cover only its use as a phase gate; AD-412 searches for mechanisms to enforce prose rules, Probity included.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Ruled: protected state plus checks of the result enforce the process, not a phase state machine; recorded in docs/decisions/enforcement-model.md and linked from the HLD's Key Design Decisions. Sandbox baseline with attack fixtures first (AD-160), then the result checks (AD-181, AD-182, AD-190, AD-193); in-session hooks record state and give feedback without blocking phase transitions. Probity is not adopted as a phase gate; a hook that blocks one tool call on a deterministic rule is not ruled out, and which prose rules deserve such checks is AD-412. The developer adds that newer models follow complex instructions better, so a state machine may not be needed. A thin state layer is revisited only if the ledger shows skipped steps the result checks missed (AD-221). Cascade: HLD line 42 now reads 'checks of the result' instead of 'a small state machine', and AD-159 checks it against the decision; AD-160 and AD-221 reference the decision; AD-102's search runs only if AD-221 rules a layer is needed; AD-412 commented. Risk: a skipped step that leaves no trace in the result is caught only by review.
<!-- SECTION:FINAL_SUMMARY:END -->
