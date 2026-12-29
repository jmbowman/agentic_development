---
id: AD-559
title: Triage the trigger-rule trial's runs and record the result
status: To Do
assignee: []
created_date: '2026-12-25T07:18:45Z'
labels: []
milestone: m-5
dependencies:
  - AD-558
references:
  - docs/trials/2026-12-25-prior-art-search-trigger-rule.md
  - docs/wiki/pre-registered-trials.md
  - docs/wiki/what-agents-follow.md
priority: medium
type: review
ordinal: 147000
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
Once AD-558's runs are made, count them and apply the keep-or-drop rule that docs/trials/2026-12-25-prior-art-search-trigger-rule.md fixed before the runs. Work in the checkout the runs were made in: the results folders and the batch logs under `tmp/trials/` are gitignored and exist nowhere else. Read the counts from each results folder's `aggregate-result.json` and the batch logs, check the A/A gaps first, and report a null like any other result, as docs/wiki/pre-registered-trials.md says under *Reporting*. Where the trial's rules call for a re-run (a run that was never graded, a failed A/A check, one firing in the opposite case), give the developer its command from the trial file and wait for those runs before applying the rule. The rule isn't adjusted to the results: where it turns out to be wrong, say so under *Deviations* beside what the rule as written gives.

The developer rules keep, change or drop; the outcome line records the ruling. The trial's file is the record of the outcome until the practice ledger exists (AD-197).

**Why it matters:** A trial whose result isn't written up against its own rule shows no more than the runs before it did.

**Why an agent:** counting, the rule's arithmetic and the log rows; the developer makes the ruling
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The trial file's Deviations and Results sections are filled in as the guide says, a null included, with each figure computed by a command the file gives
- [ ] #2 The row of the keep-or-drop rule that applies is named, and the developer's ruling is recorded under Outcome with one of the four labels
- [ ] #3 The eval runs have their review-log rows, and the four no-trigger cases' rows in evals/prior-art-search/latest-results.md are updated
- [ ] #4 docs/wiki/what-agents-follow.md states the rule's result in the trial's terms and links the trial file
<!-- AC:END -->
