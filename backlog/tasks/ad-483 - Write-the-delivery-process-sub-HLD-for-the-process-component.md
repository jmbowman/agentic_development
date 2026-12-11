---
id: AD-483
title: Write the delivery-process sub-HLD for the process component
status: Done
assignee: []
created_date: '2026-12-10T13:11:14Z'
updated_date: '2026-12-11T04:57:36Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/decisions/process-component.md
priority: high
type: docs
ordinal: 104000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 55762320-b9ff-4b7d-9688-1e4c795eda1a
    role: created
    date: '2026-12-10'
  - agent: claude-code
    id: 7020dbaf-2b35-4fc4-b9af-b39540d584db
    role: worked
    date: '2026-12-10'
  - agent: claude-code
    id: 7020dbaf-2b35-4fc4-b9af-b39540d584db
    role: finished
    date: '2026-12-11'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/process-component.md (Question 1) designs the development process as a sub-HLD, `delivery-process` in `docs/intent/delivery-process/`, HLD-shaped and owning no specs, with a leaf LLD per mechanism beneath it (`delivery-loop`, review ledger, review orchestration, gates and hooks, test evidence), each designed when it is built. Write the sub-HLD through LID: the shared vocabulary (slice, checkpoint, wave, finding, ruling, fork), the flow between steps, the review ledger record as the contract the leaves read and write, the leaves and what each owns (the decision doc's Question 1 table), and the existing segments it cites (task tracker, session wrap-up and its subagent notes hooks, LLD probes). Leaves for unbuilt mechanisms are not written. Link it from the HLD's Process row and Process guardrails section, and add it to `docs/arrows/index.yaml`.

**Why it matters:** every process build task waits on it, so that none is built before the design it builds into exists.

**Why an agent:** design drafting through LID from a ruled decision; the developer rules at the checkpoints
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The sub-HLD exists under docs/intent/delivery-process/ and defines the shared vocabulary, the flow between steps and the ledger record as its leaves' contract
- [x] #2 The HLD links it from the Process row and the Process guardrails section
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Wrote docs/intent/delivery-process/delivery-process-design.md, the sub-HLD for the process component (prefix DLV, no specs): vocabulary, flow and owner table, the five leaves with their tasks, and the review ledger contract (eight record kinds with writers, readers and invariants). Linked it from the HLD Process guardrails section and Process row and from the README status. docs/arrows/index.yaml left to AD-216 by the developer at intake, with a note on AD-170. Review: six waves, escalating after wave 5 (ruled patch) and stopping at wave 6; deferred findings recorded on AD-163, AD-164 and AD-486. Verified with mise run check, mise run lid and mise run tasks -- check. Risk: the every-phase cadence is described differently by the two decision docs; the sub-HLD leaves its details to the delivery-loop leaf (AD-486).
<!-- SECTION:FINAL_SUMMARY:END -->
