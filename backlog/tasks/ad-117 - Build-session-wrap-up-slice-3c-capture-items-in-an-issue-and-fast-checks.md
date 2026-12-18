---
id: AD-117
title: 'Build session-wrap-up slice 3c: fast checks'
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
  - spec
milestone: m-4
dependencies: []
references:
  - README.md#Status
  - WRAP-GATE-011
  - WRAP-GATE-012
  - WRAP-GATE-032
  - WRAP-GATE-033
  - docs/intent/session-wrap-up/session-wrap-up-specs.md#Fast checks (slice 3c)
  - >-
    docs/intent/session-wrap-up/session-wrap-up-design.md#Open Questions &
    Future Decisions
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5af90670-4925-4893-9f63-86ccfe5510bf
    role: created
    date: '2026-11-04'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Implement the session-wrap-up skill's slice 3c in `skills/session-wrap-up/`: run the instruction files' fast checks after applying items. Add them to step 10, and to step 9's bullet on a new request at the confirmation, which lists the steps to finish before doing what was asked (WRAP-GATE-052). Specs: WRAP-GATE-011, WRAP-GATE-012, WRAP-GATE-032, WRAP-GATE-033. Walk it through LID (edge audit, tests first, code, review wave), add manual scripts (or scenarios) for the *(manual)* specs in `evals/session-wrap-up/manual.md`, and update the README status line. Done when the skill text carries every spec, `mise run check` passes, and the specs are marked per the repo's marker convention. Capturing items in a GitHub issue, once part of this slice, was dropped in AD-517: the developer stages the wrap-up's edits from the diff instead (the LLD's Deferring chosen items row).

**Why it matters:** Catches broken checks after applying items.

**Why an agent:** specs are written; implementation, tests and skill text are agent work
<!-- SECTION:DESCRIPTION:END -->
