---
id: AD-186
title: Rule on keeping testable design after its first slices
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
  - prior-art
milestone: m-6
dependencies:
  - AD-185
references:
  - docs/decisions/test-first.md
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#6. Tests
    first
priority: medium
type: decision
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The test-first decision (docs/decisions/test-first.md) adopts the testable-design-then-parallel variant on real slices, judged by a keep-or-drop rule and a per-slice record written in advance (AD-185) rather than by a formal three-arm trial. Once the number of slices that rule names have run, an agent summarizes their records against the rule, and the developer rules keep, change or drop, recording the ruling in the decision doc. If the records leave the question unclear, the ruling can call for a controlled comparison instead. If the variant is kept, it feeds the upstream proposal of a testable-design step to LID (AD-187).

**Why it matters:** Decides whether faster parallel test and code work holds up on this repo's slices.

**Why the developer:** chooses whether the process keeps a step it adopted on trust
<!-- SECTION:DESCRIPTION:END -->
