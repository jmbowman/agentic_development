---
id: AD-402
title: Stop the parallel-session setup adding Clash's approval hook
status: To Do
assignee: []
created_date: '2026-12-03T03:10:45Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/decisions/checkpoint-cadence.md
  - docs/intent/parallel-sessions/parallel-sessions-specs.md
  - tools/parallel-sessions/setup.py
priority: medium
type: feature
ordinal: 74000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 06726228-3d74-4fa7-b088-b5dc2b60ff36
    role: created
    date: '2026-12-02'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
tools/parallel-sessions/setup.py appends a PreToolUse entry running clash check to the Claude settings file (PAR-CLASH-001 to PAR-CLASH-005, PAR-SETUP-015, PAR-SETUP-022, PAR-SETUP-023), and the HLD, the parallel-sessions LLD, the README and docs/wiki/orca.md describe it. That hook asks the developer to approve edits, which docs/decisions/checkpoint-cadence.md rules out of the setup. Walk the parallel-sessions segment through LID so setup no longer adds the entry, and decide there what it does with an entry it finds (report it, or leave it unmentioned). Update AGENTS.md's Clash prompts rule to match. The replacement notice is a separate task, since it needs a prior-art search first.

**Why it matters:** Re-running setup with --apply puts the halting hook back.

**Why an agent:** a spec, test and code change in one segment
<!-- SECTION:DESCRIPTION:END -->
