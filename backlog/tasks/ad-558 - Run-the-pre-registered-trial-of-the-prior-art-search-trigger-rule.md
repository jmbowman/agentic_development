---
id: AD-558
title: Run the pre-registered trial of the prior-art-search trigger rule
status: To Do
assignee: []
created_date: '2026-12-25T07:18:23Z'
updated_date: '2026-12-29T23:46:31Z'
labels: []
milestone: m-5
dependencies:
  - AD-557
references:
  - docs/trials/2026-12-25-prior-art-search-trigger-rule.md
  - docs/wiki/pre-registered-trials.md
priority: medium
type: eval
ordinal: 146000
performer: human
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
Run the first pre-registered trial: 60 eval runs in two batches, with the commands at the end of docs/trials/2026-12-25-prior-art-search-trigger-rule.md. It asks whether the prior-art-search skill's always-loaded rule makes the skill run for a quick-pass request, by more than chance and noise explain, while the skill stays quiet for four of the requests the rule exempts. The earlier evidence is 0 of 3 runs without the rule and 3 of 3 with it, which no test can tell from chance.

Run both batches on one day, from a clean tree at one commit, without updating Claude Code between them, and while no other eval run is going on the machine. Check batch 1 as the trial file says before starting batch 2. The commands write each batch's output to a log under `tmp/trials/`; AD-559 triages from those logs and the results folders. Both are gitignored and stay in the checkout the commands ran in, so note on AD-559 which worktree that was (its name, not a path), or run AD-559's session there. If the pre-registration and the runs part ways (a batch on another day, a changed command), say so, so that it is recorded as a deviation.

**Why it matters:** It is the first use of the pre-registration procedure, and it decides whether the repo can say that an always-loaded trigger rule works here, or only that it was tried.

**Why the developer:** paid runs the developer starts themselves
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The 60 runs the pre-registration names are made with its commands, in its order, with the Claude Code version and the commit recorded before each batch
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code 45004644-dea7-446b-aef6-ab7f3231680d
created: 2026-12-29T23:46:31Z

---

When AD-548 lands, evals/README.md no longer names a model: `evals/models.toml` pins the model and the judge, `claude-sonnet-5-6` at first. The trial file says to set `MODEL` to what is pinned on the day of the runs, so take it from there. Its `TMPDIR` line then does no harm and is no longer needed.

---
<!-- COMMENTS:END -->
