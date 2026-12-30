---
id: AD-548
title: Set the eval model in one place and flag newer model versions
status: Done
assignee: []
created_date: '2026-12-24T14:05:28Z'
updated_date: '2026-12-25T07:38:34Z'
labels: []
milestone: m-5
dependencies: []
references:
  - evals/README.md
  - scripts/run_evals.py
  - docs/intent/repo-setup/repo-setup-design.md
  - AD-545
  - AD-400
priority: high
type: feature
ordinal: 143000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: ba139fd8-fb05-4344-8583-4bee78c1f268
    role: created
    date: '2026-12-24'
  - agent: claude-code
    id: 45004644-dea7-446b-aef6-ab7f3231680d
    role: finished
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Claude Sonnet 5.6 (claude-sonnet-5-6) is out, but every eval command names claude-sonnet-5-5 for the model under test and the judge: about ten places in evals/README.md, and the commands in three open tasks (AD-113, AD-338 and AD-378). Nothing says when a newer version appears, so runs go on measuring an old model until someone notices.

The developer asked for three things: move to 5.6, make a new version easy to notice, and make each switch deliberate. So the model stays pinned to a version, not to a floating alias, and a switch is a reviewed change. A switch also ends comparability: results recorded on the old model stay as they are (review-log rows, latest-results.md, prior-art notes), and any comparison under way needs a baseline on the new one. The model under test and the judge are separate settings, since changing the judge alters verdicts on unchanged output.

Ways to notice a new version, to be checked and chosen between in the design: a Renovate custom datasource or regex manager that opens a pull request (this repo already runs Renovate, but it needs a public, keyless list of model versions); a check when mise run eval starts; a scheduled workflow. The change to scripts/run_evals.py walks LID.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The model under test and the judge are each set in one tracked place, which mise run eval uses when the command names neither, and an explicit --model or --judge-model still wins
- [x] #2 Both are claude-sonnet-5-6, and no command in evals/README.md or in an open task names a model version unless it needs that one
- [x] #3 When a newer version of the pinned model is released, the developer is told without having to look, and nothing switches until they approve it
- [x] #4 evals/README.md says what a switch involves: which cases to re-run for a new baseline, and that results on the old model are kept
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: ba139fd8-fb05-4344-8583-4bee78c1f268
created: 2026-12-25T01:08:18Z

---

From AD-400's review, two facts for the design:

- Not every command in `evals/README.md` names a judge, as the description says. The task-tracker and delivery-loop commands and the one-case sandbox check pass no `--judge-model`, so they use the runner's default, Haiku. A default judge in `mise run eval` therefore changes the judge as well as the model for the task-tracker suite, which has five `llm` graders: a verdict that moves there may come from either change. The delivery-loop suite has no `llm` graders.
- This repo's Renovate preset (`renovate/default.json`) automerges every update once CI passes, and CI runs no evals. If the design picks Renovate, the model's updates need a rule with `"automerge": false`, as the preset has for LID's minor and major versions, or a switch would merge without the developer's approval (criterion 3).

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
`evals/models.toml` pins the model under test and the judge, both `claude-sonnet-5-6`, and `mise run eval` passes each unless the command names its own (SETUP-EVAL-018 to SETUP-EVAL-020). Renovate looks both up in the public list at models.dev and opens a pull request that never merges by itself (SETUP-MODEL-001 to SETUP-MODEL-009). The section Switching models in `evals/README.md` says what a switch involves. Verified with a stub runner, and with the pinned Renovate CLI: against a list the tests serve, and once by hand against models.dev, where it proposed 5.6 for both settings from 5.5. No eval was run on 5.6. Risk: a model that models.dev lists late or leaves out goes unnoticed.
<!-- SECTION:FINAL_SUMMARY:END -->
