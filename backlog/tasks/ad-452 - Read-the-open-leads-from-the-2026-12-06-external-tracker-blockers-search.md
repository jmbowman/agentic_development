---
id: AD-452
title: Read the open leads from the 2026-12-06 external-tracker-blockers search
status: To Do
assignee: []
created_date: '2026-12-07T03:14:48Z'
updated_date: '2026-12-17T17:53:15Z'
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

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-08: AD-336 designed one of this task's leads: answers an agent reads through its own tools (an MCP server) enter the task tool's cache through the lookups and answer commands (task-tracker LLD, Blocker lookup, answers an agent fetched). What this search finds now feeds that design: a back end found for a tracker is one blocker_backends entry on a machine (a command that reads the request object on standard input and prints the response), and an MCP-only route is checked against the agent-fed path. Release inclusion for packages released outside GitHub (acceptance criterion 2) is also what AD-461 needs.

2026-12-17 (AD-99): the libraries.io lead's key wasn't the cause: libraries.io is withdrawn (AD-477). Record that route as withdrawn and don't retry it. Its PyPI coverage now comes from the routes in docs/prior-art/2026-12-17-pypi-and-cross-ecosystem-search-routes.md, and its cross-ecosystem coverage from the route AD-521 chooses.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: d6d9be4f-0b4a-455e-9680-287233bd92c5
created: 2026-12-11T14:01:28Z

---

The note's refresh trigger ("when AD-336 designs proposal (2)") is met: AD-336 designed it on 2026-12-08. When this task updates the Verdict, record what was designed (scheme references, per-machine command back ends, the agent route through lookups and answer) and check the open leads against it.

---
<!-- COMMENTS:END -->
