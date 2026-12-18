---
id: AD-525
title: Run AD-517's session wrap-up eval cases and manual scripts
status: To Do
assignee: []
created_date: '2026-12-18T12:52:42Z'
labels: []
milestone: m-4
dependencies: []
references:
  - AD-517
priority: high
type: eval
ordinal: 131000
performer: human
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5a6c76fb-67d9-4bbc-9d4c-356cb4b22148
    role: created
    date: '2026-12-18'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-517 changed the session wrap-up (in-tree items applied once chosen, out-of-tree items confirmed, scratch moves in a linked worktree, the commit-message draft, lessons about shipped rules) and added eval cases and manual scripts that haven't run. Review the seven new eval prompts first (evals/session-wrap-up/shipped-rules-publisher/, shipped-rules-plain/, shipped-rules-consumer/, scratch-worktree/, scratch-worktree-unnamed/, scratch-main-checkout/, repeat-discarded/), then run them with mise run eval, and run the manual scripts AD-517 added or rewrote in evals/session-wrap-up/manual.md (from 'Setting up the approval runs' on, the commit-message draft, and moving scratch to the main checkout) in a live Claude Code session. Paste the output for triage, so the review log gets an Evals row and an Interactive row and evals/session-wrap-up/latest-results.md gets its rows. Known gaps the scripts leave: WRAP-SCR-008's failed copy only, WRAP-COMMIT-004's earlier-session half, WRAP-GATE-008's in-tree timing; whether the eval sandbox loads .claude/rules/ links is untested.

**Why it matters:** the slice's behaviour, where the skill now writes without a second confirmation, is verified only by structure tests until these run; AD-517 and its subtasks close on these results.

**Why the developer:** paid eval runs and live interactive sessions are run by the developer.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each new eval case has a dated run triaged in the review log and latest-results.md
- [ ] #2 Each manual script AD-517 added or rewrote has a dated result line
<!-- AC:END -->
