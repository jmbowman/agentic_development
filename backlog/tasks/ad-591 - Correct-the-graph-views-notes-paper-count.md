---
id: AD-591
title: Correct the graph-views note's paper count
status: To Do
assignee: []
created_date: '2027-01-02T00:04:15Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
priority: low
priority_set_by: agent
type: chore
performer: agent
agent_tier: fast
effort: S
sessions:
  - agent: claude-code
    id: 31e70ce8-b2e2-446c-837e-a23f48c40d1a
    role: created
    date: '2027-01-01'
ordinal: 170000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/prior-art/2026-12-09-useful-docs-site-graph-views.md's Papers section says "95 papers after merging and deduplication", but its table held 96 paper rows before the 2027-01-01 supplied-papers slice (git show of the note at that slice's base), besides its eight bold section rows. The mismatch predates that slice, which left it alone.

**Why an agent:** a recount and a one-line fix.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The Papers section's count equals the number of paper rows in its table, section rows excluded
<!-- AC:END -->
