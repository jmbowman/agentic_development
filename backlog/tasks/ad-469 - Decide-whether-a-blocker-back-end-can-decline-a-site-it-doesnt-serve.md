---
id: AD-469
title: Decide whether a blocker back end can decline a site it doesn't serve
status: Done
assignee: []
created_date: '2026-12-09T01:08:37Z'
updated_date: '2026-12-11T05:18:13Z'
labels:
  - loose-end
milestone: m-1
dependencies: []
priority: medium
type: decision
ordinal: 105000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: d6d9be4f-0b4a-455e-9680-287233bd92c5
    role: created
    date: '2026-12-08'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The task-tracker LLD (AD-336) keys blocker_backends in the per-machine settings by scheme name only, and lookups marks a scheme as having a back end or not by that name. A back end reads the site from the request's url and answers unreadable for a site it doesn't read. So on a machine whose jira back end serves one repo's site, another repo that declares jira for a different site, which the developer reaches only through an agent's MCP server, has its jira blockers unreadable for good: the agent may not answer references whose scheme has a back end (TASK-SKILL-056), and the brief blames a broken back end. Found by review wave 5 of AD-336 (finding U2); it fails closed. Options: a back end may decline a request for a site it doesn't serve (a response field or a sixth outcome) and the tool then treats the scheme as having no back end for that repo, so the agent route opens; or blocker_backends keyed by site as well as scheme; or accept the limit and record it in the LLD's Where a back end is named row. Settle it before AD-5.3 builds protocol 1. Why it matters: a developer with two repos sharing a scheme name for different sites can't unblock one of them. Why the developer: a protocol choice with trade-offs for every back end.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The task-tracker LLD records whether and how a back end can decline a site it doesn't serve, or records the limit, with the specs to match
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Ruled by the developer on 2026-12-11: option A, accept the limit. A machine names one command per scheme name, serving that name in every repo on the machine; when two repos use one scheme name for different sites and the command reads only one, the other renames its scheme. The common case (one tracker site per scheme name, a third-party project's tracker as a scheme of its own) never meets the limit. The ruling is recorded in the task-tracker LLD's Decisions row Where a back end is named, with the rejected options (a back end that declines a site; commands keyed by site), each addable later without breaking settings; the skill rule TASK-SKILL-061 has agents name a scheme they propose for a third-party project's tracker after that project (`apache-jira`, not `jira`), whatever the repo already declares, whether writing a blocker or delivering a draft (AD-463 builds it). Protocol 1 is unchanged, so AD-5.3 builds what the specs say.
<!-- SECTION:FINAL_SUMMARY:END -->
