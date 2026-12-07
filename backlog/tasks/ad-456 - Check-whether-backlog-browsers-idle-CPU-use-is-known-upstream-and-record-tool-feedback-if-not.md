---
id: AD-456
title: >-
  Check whether backlog browser's idle CPU use is known upstream, and record
  tool feedback if not
status: To Do
assignee: []
created_date: '2026-12-07T04:19:21Z'
labels:
  - loose-end
milestone: m-9
dependencies: []
priority: low
type: chore
ordinal: 97000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: bf521231-a1c2-4515-97d7-a144938e9938
    role: created
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
On 2026-12-06 a `backlog browser` process on the developer laptop had run for 2 days 20 hours and averaged 62% of one core (`ps`), with nobody using the board. Keeping it open for querying is useful, so the cost matters. Check Backlog.md's CLI docs, changelog and issues for whether this is known or intended (a file watcher, for example), and whether this repo's own data causes it (many worktrees, `tmp/` contents). Not checked in that session.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The cause is recorded: an entry in `docs/tool-feedback/backlog.md` with evidence, or a note in this task saying the behaviour is documented or caused by this repo's data, with the source.
<!-- AC:END -->
