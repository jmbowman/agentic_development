---
id: AD-475
title: Trial lid-tooling's Orca plugin across parallel worktrees
status: To Do
assignee: []
created_date: '2026-12-09T13:13:05Z'
labels:
  - tool-feedback
milestone: m-9
dependencies: []
references:
  - docs/tool-feedback/lid-tooling.md
  - docs/wiki/orca.md
  - tools/parallel-sessions/orca_settings_check.py
priority: low
type: spike
ordinal: 103000
performer: human
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 28c5b8f7-3f76-44ae-a330-56f12f652b5e
    role: created
    date: '2026-12-09'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
lid-tooling ships an Orca plugin (extensions/orca) that offers lid-mcp to every agent Orca launches, an Intent Navigator panel (with the IDEs' edit mode, so it can write docs/arrows/index.yaml), and a status item with the lidc check result. It needs Orca 1.4.276 or later; this machine runs 1.4.269, and tools/parallel-sessions/orca_settings_check.py knows only 1.4.269, so the trial starts with an Orca upgrade, which restarts Orca and every session in it, and with a new version entry and tests in that settings check (a parallel-sessions LID change, which could be its own task). Time the upgrade against AD-335's Orca trial, which runs on 1.4.269. Then load the plugin (orca plugin dev load, from the v0.4.0 tag or later, with lid-lsp, lid-mcp and lidc from that release on the PATH Orca starts with; since v0.4.0 the panel and status item come from lid-lsp) and run two or three agent worktrees at once. Gather evidence for: (g) in docs/tool-feedback/lid-tooling.md (the status item against a gate that runs some checks); spec-ID collisions between parallel worktrees and per-worktree LID status (not yet observed here; see the page's bug 7); and anything the plugin gets wrong in this repo. Record findings on the feedback page.

**Why it matters:** The plugin is how every agent in Orca would meet lid-tooling, and two of the feedback page's ideas wait on evidence only this trial can give.

**Why the developer:** the Orca upgrade restarts every running session, so the developer chooses when; an agent can run the trial after that
<!-- SECTION:DESCRIPTION:END -->
