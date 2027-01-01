---
id: AD-586
title: Remove or reuse the prior-art skill's rules for required settings
status: To Do
assignee: []
created_date: '2027-01-01T15:44:41Z'
labels: []
milestone: m-3
dependencies:
  - AD-521
references:
  - skills/prior-art-search/SKILL.md
  - AD-477
priority: low
type: chore
ordinal: 165000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: ac64b383-1890-476b-ac16-8ce8f64bea31
    role: created
    date: '2027-01-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
No route in the prior-art-search skill has a setting marked `required`, since libraries.io, the only one, shut down and left the route table. PRIOR-ACC-002 and PRIOR-RLY-005 are deferred because nothing can exercise them. The rules still stand in SKILL.md (the ledger states, the no-probe rule, Access settings and Relayed routes), references/sources.md (When a route fails), references/relay.md (the handoff's Routes), the header of references/settings.example.toml, the design (Steps, Access configuration, Relayed routes, Testing, Open Questions, and the Decisions row on required, optional and conditional settings), four live specs (PRIOR-PKG-018, PRIOR-SRCH-008, PRIOR-SRCH-027 and PRIOR-RLY-001, which cites PRIOR-RLY-005), and the test of the template's marks in tests/test_prior_art_skill.py. Either a new route takes a required setting, and the two specs are reopened with eval coverage, or the mark and its rules go. AD-521, which chooses the cross-ecosystem package route, may bring such a setting, so decide once it has. The eval case settings-required-missing now checks that a run with no settings file tries an optional route without credentials, invents, borrows and registers for nothing, and reports the undecided settings, so its name should change with this. The grader evals/prior-art-search/pypi-routes-offline/graders/never-queries-libraries-io.md can no longer fail, since no route names libraries.io: delete it whichever way the required-setting question goes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Either a route in sources.md has a required setting and PRIOR-ACC-002 and PRIOR-RLY-005 are open with an eval case or manual script each, or the skill, its settings template, its design, its specs and its tests no longer mention a required setting and both specs are deleted
- [ ] #2 The eval case settings-required-missing has a name that says what it checks
- [ ] #3 pypi-routes-offline has no grader for requests to libraries.io
<!-- AC:END -->
