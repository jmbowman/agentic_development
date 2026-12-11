---
id: AD-483
title: Write the delivery-process sub-HLD for the process component
status: To Do
assignee: []
created_date: '2026-12-10T13:11:14Z'
labels: []
milestone: m-6
dependencies: []
priority: high
type: docs
ordinal: 104000
references:
  - docs/decisions/process-component.md
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 55762320-b9ff-4b7d-9688-1e4c795eda1a
    role: created
    date: '2026-12-10'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/process-component.md (Question 1) designs the development process as a sub-HLD, `delivery-process` in `docs/intent/delivery-process/`, HLD-shaped and owning no specs, with a leaf LLD per mechanism beneath it (`delivery-loop`, review ledger, review orchestration, gates and hooks, test evidence), each designed when it is built. Write the sub-HLD through LID: the shared vocabulary (slice, checkpoint, wave, finding, ruling, fork), the flow between steps, the review ledger record as the contract the leaves read and write, the leaves and what each owns (the decision doc's Question 1 table), and the existing segments it cites (task tracker, session wrap-up and its subagent notes hooks, LLD probes). Leaves for unbuilt mechanisms are not written. Link it from the HLD's Process row and Process guardrails section, and add it to `docs/arrows/index.yaml`.

**Why it matters:** every process build task waits on it, so that none is built before the design it builds into exists.

**Why an agent:** design drafting through LID from a ruled decision; the developer rules at the checkpoints
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The sub-HLD exists under docs/intent/delivery-process/ and defines the shared vocabulary, the flow between steps and the ledger record as its leaves' contract
- [ ] #2 The HLD links it from the Process row and the Process guardrails section
<!-- AC:END -->
