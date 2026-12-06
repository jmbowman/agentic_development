---
id: AD-433
title: Revise the LLD probe prompts from the prior-art-search slice's runs
status: To Do
assignee: []
created_date: '2026-12-06T00:44:56Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
references:
  - tools/lld-probes/decision-coverage.md
  - tools/lld-probes/edge-case-probe.md
  - docs/intent/lld-probes/lld-probes-design.md
priority: low
type: chore
ordinal: 92000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 304e2af8-69e1-4b52-8443-a9128726558d
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Fifteen probe runs on the prior-art-search LLD (AD-47, AD-46) left the same notes several times. Decision coverage: its test ("each rejected alternative would fail a spec") marks a row uncovered when the row records a permission, since a "may" gives a spec nothing to fail (four runs); the Decisions table's rows are unnumbered, so each reader derived row numbers from file line numbers; and a cell named in a brief can be a prefix of another row's cell. Edge-case probe: a brief that names whole sections as changed puts nearly the whole LLD in scope; its coverage counts are estimates, not tallies; and the rule for opening other files is hard to apply. Check each against the probes' design before changing a prompt, since some may be intended.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The decision-coverage prompt says how to rule on a row that records a permission.
- [ ] #2 Each note above is either answered in a prompt or rejected with a reason in the task's final summary.
<!-- AC:END -->
