---
id: AD-510
title: >-
  Correct session-wrap-up's claim that an eval can't check the order of tool
  calls
status: To Do
assignee: []
created_date: '2026-12-17T03:25:53Z'
labels: []
milestone: m-4
dependencies:
  - AD-486
priority: low
type: chore
ordinal: 114000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2f6e6c13-f3dd-4a31-a292-08afbdf2aeac
    role: created
    date: '2026-12-16'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The session-wrap-up LLD (Testing: "can't check the order of tool calls") and its specs preamble ("or the order of tool calls, which an eval can't provide") say an eval can't check tool-call order. A `regex` grader with `target: trace` sees every message of a run, and the delivery-loop trigger evals (DLV-LOOP-EVAL-005, AD-486 slice 2) use one to check that a reference is read before any Write or Edit. Once those cases land the claim is false. Found in the delivery-loop intent loop, wave 26 (B2, deferred).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The session-wrap-up LLD and specs no longer say an eval cannot check tool-call order
- [ ] #2 Each (manual) session-wrap-up check of tool-call order is either moved to an eval case with a trace regex grader or kept manual with the reason stated
<!-- AC:END -->
