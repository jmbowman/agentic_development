---
id: AD-478
title: Shorten AGENTS.md into a routing file with references read on demand
status: To Do
assignee: []
created_date: '2026-12-10T03:49:37Z'
updated_date: '2026-12-10T13:15:06Z'
labels: []
milestone: m-6
dependencies:
  - AD-486
  - AD-412
references:
  - docs/wiki/success-stories/README.md
  - docs/prior-art/2026-12-09-agentic-success-stories.md
  - docs/prior-art/2026-12-06-shared-guidance-delivery.md
  - docs/high-level-design.md
  - AD-173
  - AD-275
  - AD-276
priority: medium
type: chore
ordinal: 99000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f80bed8e-2f54-48ef-93c5-4a29ac4d5c23
    role: created
    date: '2026-12-09'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Several projects profiled in docs/wiki/success-stories/ keep a short root instruction file that routes an agent to detail read only when a task touches that area, or to skills for recurring procedures (Orca 60 lines, roborev 85, pi 161); others keep one long file (mise 364 lines, Pagecord 326). This repo's AGENTS.md has grown into very long one-line rules that every session loads whole. The evidence is mixed. For a shorter root: context files added cost and helped mainly with non-standard practices (Evaluating AGENTS.md, arXiv 2602.11988), a shorter skill raised resolution (TDAD, arXiv 2603.17973), and agents followed stale instruction text over the code (arXiv 2610.30571); jdx's repos also showed instruction claims drifting from what CI does. Against: in one case study, capping AGENTS.md moved text into skills and total rule text grew 3.5 times (Lessons Outlive Their Failures, arXiv 2610.32578). The repo's own shared-guidance-delivery note (docs/prior-art/2026-12-06-shared-guidance-delivery.md) and AD-276's progressive-disclosure leads bear on the same choice. AD-372's ruling (docs/decisions/process-component.md) clarified HLD tenet 9: committed instructions live in AGENTS.md and in rule files that load by default and that AGENTS.md points to. It also sorts this repo's working rules (its appendix): the process rules move into the `delivery-loop` skill's always-loaded core and step references in AD-486, the first slice, and the rest stay this repo's own. So this task waits on AD-486 and shortens what remains in AGENTS.md, with AD-173's path-scoped rule files as one candidate home for moved rules, walking any HLD change through LID (updating tenet citations as AGENTS.md's tenet-citation rule says). AD-412's inventory of prose rules decides which rules become checks instead of moving, so this task waits on it too.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The slice records how tenet 9's clarified wording (docs/decisions/process-component.md, Question 4) applies to this repo's AGENTS.md, and any HLD change it needs is walked through LID
- [ ] #2 AGENTS.md's root holds only rules every session needs, plus a routing table naming the file to read for each area
- [ ] #3 Every working rule removed from the root is reachable from the routing table, and none is dropped without the developer's approval
- [ ] #4 Each rule that says a check or workflow enforces something names that check, and the named check exists
<!-- AC:END -->
