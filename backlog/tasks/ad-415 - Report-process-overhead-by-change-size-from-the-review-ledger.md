---
id: AD-415
title: Report process overhead by change size from the review ledger
status: To Do
assignee: []
created_date: '2026-12-05T00:38:29Z'
labels: []
milestone: m-6
dependencies:
  - AD-163
priority: low
type: eval
ordinal: 84000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2fa720f4-077d-48bd-951c-cea33604fab4
    role: created
    date: '2026-12-04'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The developer ruled (AD-157, synthesis Decision 6) that every change, small fixes included, keeps walking LID's full arrow, as AGENTS.md's LID section says (bug fixes take no short-circuit), with the overhead measured by change size and the rule revisited if small changes cost disproportionately. Practitioners skip spec-driven steps for small tasks, and one vendor benchmark found specs paid off on features but not on bug fixes; with a living spec tree a fix edits one or two existing lines, so the cost may be small, but nothing measures it. Once the review ledger exists, report per slice the change size (lines and files changed, specs touched) against the process cost (review waves, tokens, wall-clock time, checkpoint stops) and give the developer the result once enough small changes have run.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A report groups slices by change size and shows review waves, tokens and time per group
<!-- AC:END -->
