---
id: AD-405
title: Replace HLD line-number references in tasks with heading or phrase references
status: To Do
assignee: []
created_date: '2026-12-03T05:22:16Z'
labels: []
milestone: m-6
dependencies: []
priority: low
type: chore
ordinal: 77000
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 8cbde005-7c86-4e35-bfeb-6f6fc0fb2623
    role: created
    date: '2026-12-03'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Tasks and outbox drafts cite the HLD as `docs/high-level-design.md:<line>`, and every HLD edit shifts them. AD-179 added a paragraph and a Components row, which moved the references in AD-214 (`:63`), AD-178 (`:62`), AD-173 (`:61`), AD-171, AD-172 and AD-314 (`:60`) two lines off, and others in the shifted ranges (AD-140, AD-159, AD-152, outbox drafts citing 207-242). Others were stale before that: `:164` and `:167` (AD-152, AD-215, an outbox draft) land on Mermaid edges, and `:216` and `:241` on blank lines. `git log -G"high-level-design\.md:[0-9]" -- backlog` shows only the commit that created the backlog, so no HLD change since has updated them. Replace each with a heading or quoted-phrase reference (the `<file> § <heading>` form AD-265 plans to check) in `backlog/tasks/` and `backlog/outbox/`.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 No task or outbox draft cites docs/high-level-design.md by line number
- [ ] #2 mise run tasks -- check passes
<!-- AC:END -->
