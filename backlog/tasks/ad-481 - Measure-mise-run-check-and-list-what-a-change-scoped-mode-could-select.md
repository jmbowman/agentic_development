---
id: AD-481
title: Measure mise run check and list what a change-scoped mode could select
status: To Do
assignee: []
created_date: '2026-12-10T04:12:37Z'
labels: []
milestone: m-2
dependencies: []
priority: low
type: spike
ordinal: 102000
references:
  - docs/wiki/success-stories/orca.md
  - docs/wiki/success-stories/jdx.md
  - docs/high-level-design.md
  - backlog/outbox/copier-python/move-commit-hooks-to-staged-files-if-whole-project-runs-pass.md
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f80bed8e-2f54-48ef-93c5-4a29ac4d5c23
    role: created
    date: '2026-12-09'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-480 asks the developer to rule on a change-scoped check gate like Orca's pnpm check:changed. The ruling needs evidence an agent can gather first: how long mise run check takes and which of its steps take the time, and what a scoped mode could select by (changed paths, the tests that import changed modules, the specs a change cites), with what each would have missed in recent commits. HLD tenet 5 (fast hooks, complete CI) bears on it, and the copier-python outbox draft on moving commit hooks to staged files covers the hook side. Sources: docs/wiki/success-stories/orca.md, docs/wiki/success-stories/jdx.md.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A note records the measured run time of mise run check and of each step, on a stated machine and date
- [ ] #2 The note lists at least two ways a scoped mode could select checks, each with what it would have skipped in the last 20 commits
<!-- AC:END -->
