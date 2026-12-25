---
id: AD-549
title: >-
  Search for ways to define a skill's decision flow once and run it, draw it and
  brief agents from it
status: To Do
assignee: []
created_date: '2026-12-24T14:05:31Z'
labels: []
milestone: m-5
dependencies: []
references:
  - docs/prior-art/2026-12-23-following-loaded-instructions.md
  - docs/wiki/what-agents-follow.md
  - docs/decisions/enforcement-model.md
  - docs/prior-art/2026-11-05-leads-from-source-calibration.md
  - AD-102
  - AD-221
  - AD-400
  - AD-545
priority: high
type: search
ordinal: 144000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: ba139fd8-fb05-4344-8583-4bee78c1f268
    role: created
    date: '2026-12-24'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Much of what agents get wrong in skills is following a decision flow: noticing which branch applies and taking it (AD-400: none of nine quick passes took the "switch to the full method" branch). AD-400 searched for ways to get loaded instructions followed. It had one query on state machines and one on decision tables, and none on flowcharts, decision trees or BPMN, and it looked for techniques, not tools.

The developer's tentative idea: define a flow once, in a form that (1) a program can execute, (2) renders as a diagram or documentation for people, and (3) generates the context an agent needs when it starts the flow. Run the prior-art-search skill on it, software and literature routes both: formats and engines (statecharts and SCXML, BPMN, DMN decision tables, behaviour trees, Mermaid as a source, agent workflow languages), and evidence on whether agents follow a flow better as a diagram, as structured text or one step at a time. The three outputs are the need; the format is open.

What AD-400 found that bears on it, all paper-reported: a runtime that drives the steps beat the same state machine given to the model as prose by 16.8 points on average (HEXIS); a workflow graph in the agent's own prompt improved order but not outcomes, while a second agent tracking it did improve them (PolicyGuide); showing only the active step helped strong models and hurt two small ones (Compile, Then Page). So a diagram alone may not be enough, and execution may matter most.

Questions the search should leave the design able to answer: who advances the flow (a script the agent calls at each decision, or a program that calls the model), and what happens at a branch that needs judgement. The enforcement decision rules out a phase state machine that gates a session, not a script that a skill's step runs; the note should say on which side each candidate falls.

AD-102 covers state machines and BPMN for orchestrating LLM work and waits on AD-221. Its seeds are useful here. Once this search is done, say on AD-102 what is left for it, if anything.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A prior-art note gives a verdict on the three outputs together (run, draw, brief), and says which candidates cover which
- [ ] #2 The note says what evidence there is that agents follow a flow better in one form than another, tagged by what was read
- [ ] #3 The note tries the quick-pass switch rule on paper in the best candidate or format, as a worked example
- [ ] #4 docs/wiki/what-agents-follow.md links the result, and AD-102 says what is left for it
<!-- AC:END -->
