---
id: AD-524
title: >-
  Add linked-worktree seeding for WRAP-SCR-008 to the interactive-evals
  requirements
status: To Do
assignee: []
created_date: '2026-12-17T18:45:12Z'
labels: []
milestone: m-5
dependencies: []
references:
  - docs/intent/interactive-evals/interactive-evals-design.md
  - WRAP-SCR-008
  - AD-517
priority: low
type: docs
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5a6c76fb-67d9-4bbc-9d4c-356cb4b22148
    role: created
    date: '2026-12-17'
ordinal: 130000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The scratch move's manual spec WRAP-SCR-008 (copy, check, then delete each entry into the main checkout) can only run in a session rooted in a linked worktree of a scratch repo beside its main checkout. The interactive-evals design's table of what the scenarios need from the plugin doesn't list that seeding, so the plugin could ship without it. Walk it through LID as a change to the interactive-evals LLD: in the row "Seeding beyond one repo", change the first cell to "Seeding beyond one repo: a second git repo, a directory outside git, a linked worktree of the scratch repo beside its main checkout, and links in the session's home directory", and add WRAP-SCR-008 to its "Used by" cell. Found in AD-517's intent review (wave 4, W4-2).

**Why it matters:** the table is what the plugin's design is built from; a missing need leaves SCR-008 a manual script for good.

**Why an agent:** a one-row edit to a design doc.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The interactive-evals design's Seeding beyond one repo row lists a linked worktree of the scratch repo and cites WRAP-SCR-008
- [ ] #2 mise run lid passes
<!-- AC:END -->
