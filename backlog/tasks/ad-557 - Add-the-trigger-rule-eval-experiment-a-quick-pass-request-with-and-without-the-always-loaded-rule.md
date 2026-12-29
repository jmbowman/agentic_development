---
id: AD-557
title: >-
  Add the trigger-rule eval experiment: a quick-pass request with and without
  the always-loaded rule
status: To Do
assignee: []
created_date: '2026-12-25T07:18:11Z'
updated_date: '2026-12-25T07:57:40Z'
labels: []
milestone: m-5
dependencies:
  - AD-167
references:
  - docs/trials/2026-12-25-prior-art-search-trigger-rule.md
  - docs/wiki/pre-registered-trials.md
  - evals/README.md#Experiments
priority: medium
type: eval
ordinal: 145000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
    role: created
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The first pre-registered trial (docs/trials/2026-12-25-prior-art-search-trigger-rule.md) asks whether the prior-art-search skill's always-loaded rule makes the skill run for a request that asks for a quick pass only. Its baseline arm, the same request without the rule, doesn't exist: every case that carries the request appends the rule, and the runner has no option that drops a case's `append_system_prompt`. Earlier runs without the rule (0 of 3, Evals 23) were made on another day and Claude Code version, so they can't stand in for it.

Build the two arms as an experiment suite, `evals/trigger-rule/`, as evals/README.md describes experiments: `quick-pass-without-rule` and `quick-pass-with-rule`, each a copy of `evals/prior-art-search/forced-quick-pass` (prompt text, `max_turns`, `timeout_seconds`, `allowed_tools` and both graders), tagged `trigger-rule` and `online`. The baseline case has no `append_system_prompt` key, and nothing else differs. The pre-registration's *Arms* section fixes these names and contents; if one has to change, record it there under *Deviations*, not by editing the sections above it.

The existing experiment's arms differ in what a scaffold builds, and these differ in a key of `prompt.md`, so the README's sentence on what arms share needs to cover both. No paid run belongs to this task: a run made to try the harness would be a run of the trial's cells before the trial.

**Why it matters:** The trial can't run without a committed baseline arm, and a comparison against an uncommitted copy would be a claim, not a measurement.

**Why an agent:** eval cases and structure tests, with an existing experiment as the pattern
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 evals/trigger-rule/ holds the two arms the pre-registration names, and a test fails when they differ in anything but the appended rule, when either arm's prompt text, max_turns, timeout_seconds, allowed_tools or graders differ from those of evals/prior-art-search/forced-quick-pass, or when the rule arm's copy drifts from skills/prior-art-search/rules/trigger.md
- [ ] #2 tests/test_evals.py lists the suite as an experiment, and evals/README.md describes it under Experiments and links docs/wiki/pre-registered-trials.md
- [ ] #3 Every case the pre-registration's commands name exists and loads in the runner, as tests/test_evals.py checks
<!-- AC:END -->
