---
id: AD-401
title: >-
  Search for a cross-worktree conflict notice that informs an agent without
  halting it
status: To Do
assignee: []
created_date: '2026-12-03T03:10:43Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/decisions/checkpoint-cadence.md
  - docs/tool-feedback/clash.md
  - docs/prior-art/2026-11-18-parallel-session-and-worktree-management.md
priority: medium
type: search
ordinal: 73000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 06726228-3d74-4fa7-b088-b5dc2b60ff36
    role: created
    date: '2026-12-02'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Clash's PreToolUse hook makes Claude Code ask the developer to approve each edit to a file another worktree has changed, which stops a session between its checkpoints (docs/decisions/checkpoint-cadence.md obligates a notice that reaches the agent without halting it). Run the prior-art search for the replacement: something that tells the agent which worktrees have changed a file it edits, as context, with no approval prompt. Candidates to weigh include Clash run from a PostToolUse hook or with another hook output, Clash's watch mode, Orca's own features, and other tools from the 2026-11-18 parallel-session note. Carry forward Clash's known false positives (gitignored files, squash-merged branches: docs/tool-feedback/clash.md). Done when a note under docs/prior-art/ classifies the candidates and recommends one, or shows that nothing fits.

**Why it matters:** Without it, sessions in parallel worktrees learn of overlapping edits only at merge.

**Why an agent:** a prior-art search with the skill's own procedure
<!-- SECTION:DESCRIPTION:END -->
