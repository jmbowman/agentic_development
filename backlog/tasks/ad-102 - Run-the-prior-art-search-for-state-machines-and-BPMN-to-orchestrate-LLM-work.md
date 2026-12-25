---
id: AD-102
title: Run the prior-art search for state machines and BPMN to orchestrate LLM work
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-24T14:05:48Z'
labels:
  - prior-art
milestone: m-3
dependencies:
  - AD-221
references:
  - >-
    docs/prior-art/2026-11-05-leads-from-source-calibration.md#State machines
    and BPMN for orchestrating LLM work
  - docs/decisions/enforcement-model.md
  - AD-549
priority: low
type: search
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Seeds: statelyai/agent, justinstimatze/stull, conductor-oss/conductor, a blog comparison of 13 agent orchestrators, and papers Bounded Loops (2609.27871), MCP Workflow Engine (2605.00827), MetaAgent (2507.22606), BPMN extension for human-agentic workflows (2412.05958), AgentSPEX (2604.13346), A Formal Hierarchical Architecture for Agentic Orchestration (2607.11138). Run the prior-art-search skill and save a note. Done when a verdict is recorded. The 2026-11-09 and 2026-11-10 process notes may overlap; check them first.

**Why it matters:** A phase state machine is ruled out as a planned component (docs/decisions/enforcement-model.md); run this search only if AD-221 rules that a thin state layer is needed, and it then informs how to build it. If AD-221 rules against the layer, close this task as not needed.

**Why an agent:** Runs the search skill
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-24: AD-549 searches for ways to define a decision flow once and run it, draw it and brief agents from it, and starts from the seeds above. It does not wait for AD-221. Check what it leaves for this task before running this search.
<!-- SECTION:NOTES:END -->
