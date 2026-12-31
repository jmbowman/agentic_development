---
id: AD-583
title: Run mise run skills on macOS
status: To Do
assignee: []
created_date: '2026-12-31T00:16:38Z'
labels:
  - loose-end
milestone: m-2
dependencies: []
references:
  - AD-580
  - mise.toml
priority: low
type: chore
ordinal: 162000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 74fedf90-fc50-4ed3-b207-4e56020ec31c
    role: created
    date: '2026-12-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The skills task in mise.toml makes the links in .agents/skills/ with a small shell script (AD-580). It uses only POSIX.1-2024 utilities and was run under dash, bash and busybox sh on Linux, but its behaviour with the BSD readlink, ln, rm and basename of macOS was judged only by reading. mise.toml pins a Linux build of lidc, so a full mise run setup may not work there: running the script of the task on its own is enough.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 On macOS, the script links each installed skill, removes a link whose skill is gone, and exits 0 on a second run
<!-- AC:END -->
