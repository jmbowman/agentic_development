---
id: AD-376
title: Give subagents a way to hand back requests for a service another agent holds
status: To Do
assignee: []
created_date: '2026-11-28T13:42:16Z'
updated_date: '2026-12-24T05:58:26Z'
labels: []
milestone: m-3
dependencies: []
references:
  - skills/prior-art-search/SKILL.md
  - skills/prior-art-search/references/verification.md
  - skills/prior-art-search/references/sources.md
  - AD-325
priority: low
type: feature
ordinal: 62000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 7157dd5d-780c-45f6-b77a-c279a28515c2
    role: created
    date: '2026-11-28'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The prior-art-search skill gives each service to one agent at a time and says other requests to a service go through the agent that holds it (references/sources.md Rate limits; SKILL.md "Working in parallel"). A subagent cannot reach another agent, though: it returns only the records in references/verification.md, and none of them can say that a request to another service is owed. Examples: an OpenAlex subagent that finds a publisher PDF refused (ACM answered 403) and an arXiv HTML copy it may not fetch; an OpenAlex get for a legal copy; a substitute search. The paper then stays abstract only though a legal copy exists. Found in the AD-325 review (wave 5) and deferred as a general handoff design rather than a one-row patch.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 SKILL.md's Working in parallel section and verification.md's subagent records say how a subagent reports a request it owes to a service it does not hold
- [ ] #2 The coordinator is told to send each such request to the agent that holds the service, or make it itself between that agent's turns
- [ ] #3 Rows that send a request through the agent that holds a service (the OpenAlex row's arXiv HTML clause among them) point to that mechanism
- [ ] #4 The skill says whether a curl retry after a fetch-tool 403 that also meets a 403 or a challenge counts as the refusal
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Related: the relayed routes (LLD Relayed routes; PRIOR-RLY-001 to PRIOR-RLY-029) give a different kind of outside worker, a relay reached through the developer, its own handoff and return. They don't settle how an ordinary subagent reports a request it owes to a service another agent holds, which stays this task's work.

2026-12-24: AD-533 narrows two parts of this task. For a paper that would go on "Worth retrieving manually", the main agent now looks for another legal copy at step 12 (skills/prior-art-search/references/papers.md), so the description's example, a publisher's PDF that refused a subagent while arXiv has a copy, still leaves a paper abstract only just for the papers that don't bear on the verdict. And papers.md, "Download it", defines a refusal for a paper's copy (an HTTP 403 or a challenge page that a script meets, among others), which answers criterion #4 for papers: point to that definition and don't write a second one.
<!-- SECTION:NOTES:END -->
