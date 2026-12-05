---
id: AD-102
title: Run the prior-art search for state machines and BPMN to orchestrate LLM work
status: To Do
assignee: []
created_date: '2026-11-16'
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
