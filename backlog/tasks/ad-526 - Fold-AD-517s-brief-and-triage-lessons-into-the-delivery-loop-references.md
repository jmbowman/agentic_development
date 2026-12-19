---
id: AD-526
title: Fold AD-517's brief and triage lessons into the delivery-loop references
status: To Do
assignee: []
created_date: '2026-12-18T14:26:02Z'
updated_date: '2026-12-19T01:31:15Z'
labels: []
milestone: m-6
dependencies: []
references:
  - AD-486
  - AD-517
priority: low
type: docs
ordinal: 132000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5a6c76fb-67d9-4bbc-9d4c-356cb4b22148
    role: created
    date: '2026-12-18'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-517's review loops (session wrap-up, 2026-12-17 to 18: intent waves 1-4, delivery waves 1-7) turned up brief and triage lessons for skills/delivery-loop/references/briefs.md and references/review-loop.md. AD-486, where such lessons collected, is Done.
- After a change to a specs file's Terms, list every [x] spec that uses a redefined term and check it against the code or skill text: widening "the instruction files" to include .claude/rules/ left WRAP-RULE-001 false through three waves.
- Search for a changed rule by its verbs (approv|confirm|choose|writes nothing) and by the task IDs that carried it, not only by its phrases: phrase searches missed "writes nothing unconfirmed" in docs/decisions/checkpoint-cadence.md and AD-131 ("issue capture").
- For a skill that runs shell commands, have reviewers also run them from a subfolder of the repo: two delivery waves found git commands that answered wrongly there (rev-parse's output form, relative paths given to check-ignore and ls-files).
- Recursive greps need -R to follow the .claude/rules/ link, and should exclude .pytest_cache and .venv as well as __pycache__.
- Don't cite gitignored tmp/ decision-log rows in tracked task text, which outlives the worktree; cite the LLD's Decisions row or another tracked record.
- On the open question of one-phrase fixes (how triage applies "worth another wave on its own" when a wave runs anyway): AD-517's triage let a correct one-phrase fix ride with a batch that had a finding accepted on its own merits, only in a file the change already edits, and rejected one in a file the change didn't touch (intent wave 3, W3-3).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 references/briefs.md and references/review-loop.md carry each lesson, or the task records why one is left out
- [ ] #2 The delivery-loop LLD and specs reflect any change of rule
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: be962358-98f4-47c1-bd41-299ec9b6501c
created: 2026-12-19T01:31:15Z

---

From the AD-99 review loop: a brief that asks for a whole-repo recursive grep should exclude `.venv/`, `__pycache__/` and `_vendor/`, or suggest `git grep`, which skips ignored files. Otherwise the hits include beartype's files under `.venv/`, compiled `.pyc` files and the gitignored `commit-message.md` (briefs.md's grep bullet excludes `__pycache__` only for greps over a skills folder).

---
<!-- COMMENTS:END -->
