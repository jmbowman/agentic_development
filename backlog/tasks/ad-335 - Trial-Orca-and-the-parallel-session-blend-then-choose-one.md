---
id: AD-335
title: Trial Orca and the parallel-session blend, then choose one
status: To Do
assignee: []
created_date: '2026-11-20T13:51:00Z'
updated_date: '2026-12-03T13:22:22Z'
labels: []
milestone: m-6
dependencies:
  - AD-334
references:
  - docs/prior-art/2026-11-18-parallel-session-and-worktree-management.md
priority: medium
type: decision
ordinal: 25000
performer: human
effort: L
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once AD-334's setups are installable, use each for about a week of parallel sessions in this repo: Orca pinned to a vetted release with worktrees deleted through the app's Delete dialog, which lists the uncommitted, untracked and gitignored files at risk (the CLI's orca worktree rm doesn't check gitignored files), and the blend (claude agents, --worktree or Worktrunk, Clash, the gitignored-files guard and the session-count status line). Compare how well each keeps sessions unblocked, how setup, cleanup and conflicts felt, and anything either lost. Then choose one, or a mix, and update the verdict in docs/prior-art/2026-11-18-parallel-session-and-worktree-management.md if it changes.
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: d7b6ac42-ae0a-43d4-910b-471bd3b28ac7
created: 2026-11-22T15:33:00Z

---

2026-11-22: the developer chose to try Orca first, since it also serves as a session and terminal manager. The blend is built (AD-348) only if Orca falls short, so this trial is now: use Orca with Clash, then decide whether it's good enough or the blend is needed.

---

author: 27e13044-1d02-40c4-90d7-0134d1214b1d
created: 2026-11-23T12:08:00Z

---

2026-11-23: Orca's side of the trial can start. Orca 1.4.269 is installed through tools/parallel-sessions/ and starts from its menu entry with usage reporting off; Clash 0.2.0 is installed and its PreToolUse entry is in ~/.claude/settings.json. Still to do first: a smoke test (edit a file in one worktree, then have an agent edit it in another, and expect a prompt naming the first), and run `mise run skills` in each new worktree until AD-349. The blend's custom pieces are now AD-348.

---

author: 27e13044-1d02-40c4-90d7-0134d1214b1d
created: 2026-11-24T00:17:00Z

---

The Clash prompts rule (tell the developer about a flagged edit; run clash check after a rejected one) is in this repo's AGENTS.md for the trial. Clash runs in every repo on the machine, so if the trial keeps Clash, move the rule to the developer's user-level instructions, which are edited from a session in the repo that holds them.

---

author: 06726228-3d74-4fa7-b088-b5dc2b60ff36
created: 2026-12-03T03:19:04Z

---

2026-12-02: Clash's PreToolUse entry was removed from the developer's ~/.claude/settings.json under docs/decisions/checkpoint-cadence.md, since its approval prompt halts sessions between checkpoints. From here the trial runs Orca without a conflict notice. AGENTS.md's Clash prompts rule now says to carry on and name the file and worktrees at the next checkpoint. AD-401 searches for a notice that informs without halting; AD-402 stops the setup script adding the entry.

---

author: 4ffcb5e0-fe9a-4a23-ba22-c7d80c0b4ffb
created: 2026-12-03T13:22:22Z

---

Review of the 2026-12-03 Orca removal-advice fix found the prior-art note (docs/prior-art/2026-11-18-parallel-session-and-worktree-management.md, line 49) wrong to say Orca checks gitignored files "only inside its GUI": workspace cleanup, including `orca-ide workspace cleanup`, also runs the at-risk check (3c19574 `src/main/ipc/workspace-cleanup/workspace-cleanup-git-evidence.ts`). Only `orca-ide worktree rm` skips it. Correct that clause when this task revises the note's verdict.

---
<!-- COMMENTS:END -->
