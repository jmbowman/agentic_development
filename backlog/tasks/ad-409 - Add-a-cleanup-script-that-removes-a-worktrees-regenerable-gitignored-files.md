---
id: AD-409
title: Add a cleanup script that removes a worktree's regenerable gitignored files
status: To Do
assignee: []
created_date: '2026-12-04T03:27:15Z'
labels: []
milestone: m-6
dependencies: []
references:
  - AD-348
priority: low
type: feature
ordinal: 81000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 4ffcb5e0-fe9a-4a23-ba22-c7d80c0b4ffb
    role: created
    date: '2026-12-03'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A worktree accumulates gitignored files that are safe to delete: APM's output (.apm-local/, apm_modules/, the non-symlinked skills under .claude/skills/ and the links to them under .agents/skills/), .venv/, tool caches and __pycache__/, and reference clones of public repos under tmp/. Removing these first leaves only what needs a look before a worktree is deleted, so Orca's Delete dialog (or the developer) sees a short list. AD-348's planned gitignored-files guard needs the same list of what counts as regenerable, so the two should share it rather than each keep its own.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Run in a worktree, the script lists what it would remove and removes it only when asked, keeping anything not on the regenerable list
- [ ] #2 The regenerable list is defined once and used by both this script and the gitignored-files guard
<!-- AC:END -->
