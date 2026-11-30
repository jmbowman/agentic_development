---
id: AD-388
title: Point prior-art-search agents to the repo-request rules where they meet a 404
status: To Do
assignee: []
created_date: '2026-11-30T13:13:13Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - PRIOR-SRC-023
  - PRIOR-SRC-025
  - skills/prior-art-search/references/verification.md
priority: low
type: chore
ordinal: 66000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 70edc34e-2a3a-4ac7-9644-d1b762d9e41b
    role: created
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
verification.md's Repo requests section (ask again later after a 404 for a listed repo or a failed request; list a still-unreachable repo under "Could not verify" with each attempt's date) is linked from SKILL.md only through step 6's "renames" link and Lookalike copies. The main agent meets 404s in step 9 and in verification.md's Reading source, whose item 4 ("for a candidate with no reachable forge") reads as going straight to the registry archive, and SKILL.md's Report section doesn't mention listing unreachable repos with dates. Add a pointer from step 9 and Reading source item 4 to Repo requests, and the dated "Could not verify" entry to the Report section. Found by review wave 2 of the AD-339/AD-324 change.

Also give the second request an end: a subagent sent to ask for a repo again is told by the rules block to return another "ask again" undone record, which verification.md says is always done. Say instead that a subagent sent to ask again records the failure and its date, after which "Could not verify" applies (found by review wave 4).
<!-- SECTION:DESCRIPTION:END -->
