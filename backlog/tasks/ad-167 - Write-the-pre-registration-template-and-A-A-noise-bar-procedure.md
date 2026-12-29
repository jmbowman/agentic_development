---
id: AD-167
title: Write the pre-registration template and A/A noise-bar procedure
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-25T07:22:48Z'
labels:
  - prior-art
milestone: m-6
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#What to
    measure
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#15.
    Evaluating the process itself
  - docs/wiki/pre-registered-trials.md
  - docs/trials/template.md
  - docs/trials/2026-12-25-prior-art-search-trigger-rule.md
priority: medium
type: docs
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
    role: worked
    date: '2026-12-25'
  - agent: claude-code
    id: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
    role: finished
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A committed template for process changes: question, cases, metric, repetitions, keep-or-drop rule, committed before the runs; an A/A run (same arm twice) gives the noise bar; at least 3-5 runs per cell; nulls reported; a practice ledger (held, changed shape, did not survive, still testing) records outcomes. Methods from agentops, musthold and tamperward. Done when the template and procedure are in docs/ and a first pre-registration uses it.

**Why it matters:** Lets process changes be judged against noise, not anecdote.

**Why an agent:** documentation and template writing
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The procedure is a wiki guide, docs/wiki/pre-registered-trials.md: when a trial is worth running, the terms, the steps, the A/A run (every arm in two batches, arms alternating, the noise bar the largest gap between two batches of one arm), what counts of 3 to 10 runs can and cannot show under a two-sided Fisher exact test at 0.05, and how a result, a null included, is reported. The template is docs/trials/template.md, and docs/trials/ holds one dated file per controlled comparison, the kind of trial the guide is for. The first pre-registration, docs/trials/2026-12-25-prior-art-search-trigger-rule.md, covers the prior-art-search skill's always-loaded rule: a quick-pass request with and without the rule, and the four no-trigger cases as the opposite case, 60 runs in two batches, with its keep-or-drop rule and commands. It records no results. Its baseline arm does not exist yet, so AD-557 builds it, AD-558 is the developer's runs and AD-559 the triage. Each trial file ends with an Outcome line in the practice ledger's four labels, which AD-197 can collect. The guide's figures for pass-or-fail counts were computed exactly and checked against scipy 1.18.1, and the guide gives their commands; its two figures for a measured metric are simulated, and say so. Verified by mise run check. Not done here: no HLD line (two other branches are changing the HLD), no always-loaded rule that requires a trial, and no link from evals/README.md, which AD-557 adds.
<!-- SECTION:FINAL_SUMMARY:END -->
