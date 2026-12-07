---
id: AD-452
title: Read the open leads from the 2026-12-06 external-tracker-blockers search
status: To Do
assignee: []
created_date: '2026-12-07T03:14:48Z'
labels: []
milestone: m-1
dependencies: []
references:
  - docs/prior-art/2026-12-06-external-tracker-blockers.md#Verdict
priority: medium
type: search
ordinal: 95000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: d6ba4099-5780-4c99-ab21-c552eb23e7fa
    role: created
    date: '2026-12-07'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The search in docs/prior-art/2026-12-06-external-tracker-blockers.md stopped after round 5, at the developer's call, while rounds were still adding serious candidates, so its verdict is inconclusive. Open leads: the round 5 seeds (shoal, agent-fleet's watch engine, jobshop, swarm, J.A.R.V.I.S.'s watch checks), classified but not yet snowballed; back ends reachable only through an agent's tool connection (an MCP server), which a CLI resolver cannot call (the MCP Registry and PulseMCP routes, not searched), and whether answers an agent fetches could enter the task tool's cache; release inclusion (U3) for packages released outside GitHub releases, such as PyPI or npm, for which no back end was found; libraries.io, unavailable because its key was rejected. Read them under the prior-art-search skill and update the note's verdict, candidates and Snowball rounds.

**Why it matters:** AD-336 designs blocker resolvers from this note. Some sites reach a tracker only through an approved integration such as an MCP server, and the note found no back end for that case.

**Why an agent:** a search task with the leads listed.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The note's Snowball rounds record a round seeded from the round 5 seeds, and its ledger has the MCP Registry and PulseMCP searched for back ends reachable only through an MCP server
- [ ] #2 The note says whether a back end was found for release inclusion of packages released outside GitHub releases
<!-- AC:END -->
