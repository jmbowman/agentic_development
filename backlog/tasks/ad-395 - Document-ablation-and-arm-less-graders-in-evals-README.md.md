---
id: AD-395
title: Document `--ablation` and arm-less graders in evals/README.md
status: Done
assignee: []
created_date: '2026-11-30T17:54:19Z'
updated_date: '2026-12-25T07:38:35Z'
labels:
  - loose-end
milestone: m-5
dependencies: []
priority: low
type: docs
ordinal: 71000
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 70edc34e-2a3a-4ac7-9644-d1b762d9e41b
    role: created
    date: '2026-11-30'
  - agent: claude-code
    id: 45004644-dea7-446b-aef6-ab7f3231680d
    role: finished
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
`evals/README.md` suggests `--ablation none` for iterating on one case. But it doesn't say what that changes, such as whether the no-plugin baseline arm still runs. It also doesn't say which arm a grader without an `arm:` field runs in. Briefs and run commands guessed at both: AD-385's command leaves `--ablation` out to keep the baseline arm.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The README says what each `--ablation` value runs, and which arms a grader without `arm:` applies to, each taken from the runner's docs or source
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The section Arms and `--ablation` in `evals/README.md` says what each value runs, and which arms a grader without `arm:` is scored in, both taken from the plugin evals docs of Claude Code.
<!-- SECTION:FINAL_SUMMARY:END -->
