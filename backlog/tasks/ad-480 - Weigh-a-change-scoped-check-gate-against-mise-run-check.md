---
id: AD-480
title: Weigh a change-scoped check gate against mise run check
status: To Do
assignee: []
created_date: '2026-12-10T03:49:40Z'
labels: []
milestone: m-2
dependencies:
  - AD-481
priority: low
type: decision
ordinal: 101000
references:
  - docs/wiki/success-stories/orca.md
  - docs/wiki/success-stories/jdx.md
  - docs/prior-art/2026-12-09-agentic-success-stories.md
  - docs/high-level-design.md
  - backlog/outbox/copier-python/move-commit-hooks-to-staged-files-if-whole-project-runs-pass.md
performer: human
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
Orca gives agents one change-scoped gate (pnpm check:changed: format, lint, typecheck, the tests that import the changed files, the ratchets the paths select), caches a pass and leaves the full suite to CI; mise asks cloud agents to run only the end-to-end tests for the area they changed. Seven of ten profiled projects have one local gate that matches CI, which this repo already has in mise run check, but it runs everything on every call. Decide whether a change-scoped mode would cut agent wait time without letting failures through to CI, and what it would select by, weighed against HLD tenet 5 (fast hooks, complete CI) and the copier-python outbox draft on moving commit hooks to staged files. AD-481 gathers the measurements and the selection options first. Sources: docs/wiki/success-stories/orca.md, docs/wiki/success-stories/jdx.md and docs/prior-art/2026-12-09-agentic-success-stories.md.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The ruling, citing AD-481's measurements, is recorded in the doc that governs the check
<!-- AC:END -->
