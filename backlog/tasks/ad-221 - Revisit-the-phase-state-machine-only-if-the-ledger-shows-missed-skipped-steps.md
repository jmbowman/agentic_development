---
id: AD-221
title: Revisit the phase state machine only if the ledger shows missed skipped steps
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
  - prior-art
milestone: m-6
dependencies:
  - AD-142
  - AD-163
  - AD-181
  - AD-182
  - AD-193
  - AD-186
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#Build
    order
  - docs/prior-art/2026-11-13-doctrine.md#Ideas worth testing
  - docs/decisions/enforcement-model.md
priority: low
type: decision
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Deferred slice 11: a thin layer over protected state, built only if data from slices 2-8 shows skipped steps that the result checks miss. Doctrine's lesson applies: gate only transitions nothing else would catch and label the rest (advance, back-edge, skip). Trigger: review the ledger after several slices have run under the new checks (docs/decisions/enforcement-model.md). Its dependencies are met when the checks are built, not when they have run on several slices; the dependency on AD-186 (the testable-design keep-or-drop ruling, made after its first slices have run under the checks) stands in for that, and the ruling waits for enough slices whatever the dependencies say. The ruling starts from a summary of what the ledger showed over the slices run so far, in particular any skipped steps the result checks missed.

**Why it matters:** Avoids building the largest custom piece without evidence.

**Why the developer:** a judgment about whether the data justifies building
<!-- SECTION:DESCRIPTION:END -->
