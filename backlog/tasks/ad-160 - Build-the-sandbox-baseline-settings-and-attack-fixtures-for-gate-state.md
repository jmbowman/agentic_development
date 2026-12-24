---
id: AD-160
title: Build the sandbox baseline settings and attack fixtures for gate state
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-23T08:09:09Z'
labels:
  - prior-art
milestone: m-6
dependencies:
  - AD-143
  - AD-161
  - AD-483
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#13.
    Enforcement and its calibration
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#Build
    order
  - docs/decisions/settings-tiers.md
  - docs/decisions/enforcement-model.md
  - docs/prior-art/2026-12-14-prose-rule-enforcement.md
  - docs/prior-art/2026-12-14-prose-rule-inventory.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Slice 1 of the build order: configure sandbox on, a protected directory for gate state, permission denies for the file tools, the unsandboxed escape removed, fail-if-unavailable, credential reads denied, plus a fixture suite that attacks each bypass (encoded commands, interpreters, heredocs, symlinks, file tools, the unsandboxed request) and must refuse all. The first test is the undocumented precedence of a write-deny inside the working directory; also check that `.claude/skills` being write-denied does not break the skills-install task run through the shell. Per the settings-tiers decision (docs/decisions/settings-tiers.md), the fixtures also record, for each key, which tiers (managed, user, repo) honour it and which wins when they disagree, and the repo's keys are placed by that record; the repo's SessionStart check reports when the sandbox is not active or a non-negotiable key is missing. Cases at the managed and user tiers need machine-level files that only the developer places: for those, the agent writes the fixture files and the exact commands to install, run and restore them, then stops for the developer to run them, and records the results in the tier record. Done when the fixtures pass on Linux at every tier, with the developer-run tier cases recorded, and run again on each Claude Code update.

**Why it matters:** Its answer decides how much machinery every later gate needs.

**Why an agent:** configuration and fixtures a coding agent can write and run locally once the sandbox is installed
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
From the AD-412 prior-art note on enforcing prose agent rules (2026-12-14): the questions the note leaves to fixtures this task builds.

1. Whether `allowManagedHooksOnly` blocks project hooks, plugin hooks, and the hooks of a plugin force-enabled in managed `enabledPlugins` (the hooks docs say force-enabled plugins are exempt; the note's Q3 turns on it).

2. Whether a Read deny rule on the settings file blocks the prior-art-search skill's `python3 -I -c` read of `.config/prior-art-sources.toml` (inventory row 56).

3. Whether Claude Code adds its own sandbox write-deny for `.claude/settings.json`; sandbox-runtime's built-in list does not name it (the note's Limitations).

4. Whether sandbox write denies (shell) and `Edit` denies (file tools) on a path under the home directory hold against the agent's own shell and file tools, for Reconc's session-state root (`~/.reconc/sessions/claude/` by default, or where `RECONC_CLAUDE_STATE_DIR` or `RECONC_HOME` moves it), should AD-215 adopt Reconc (the note's Q3).

5. Whether the sandbox write scope and `Edit` denies built from inventory rows 1 and 41 leave `git fetch` in a linked worktree its writes (objects, remote refs, their reflogs, `packed-refs` with its lock and temp files, the worktree's `FETCH_HEAD`), including `git fetch --prune` with packed remote refs, and leave `mise run check`, `mise run skills` (`apm install`), `mise install` and `uv sync` their cache and install writes under the home directory. Run each under the confine.

2026-12-23 (AD-412, wave 5 review): two corrections to inventory rows 1 and 41 (`docs/prior-art/2026-12-14-prose-rule-inventory.md`) to apply when building the confine from them.

1. **Pruning fetch.** When `git fetch --prune` drops a packed ref, git doesn't write `packed-refs` in place: it creates `.git/packed-refs.lock` and `.git/packed-refs.new` and renames `.new` over `packed-refs` (strace on git 2.53.0, linked worktree, refs packed with `git pack-refs --all`). So an allowance on the file alone fails. In a linked worktree the allowance has to be the main checkout's `.git/` directory itself, less row 1's denies, which then have to name the main checkout's own `.git/index`, `.git/HEAD` and `.git/refs/heads/**` as well as the worktree's `.git/worktrees/<name>/index` and `HEAD`. Branch deletion stays blocked by the `refs/heads/**` deny even for a packed branch, since git takes `refs/heads/<name>.lock` first.

2. **Caches.** Row 41's "(uv's, mise's and prek's, under the home directory)" is not the complete set. `mise run check` runs `apm install --frozen` (through `test` and `skills`, `mise.toml:41-42`, `:64`, `:102-103`), which writes APM's directories under the home directory, and `mise install` installs `npm:renovate` through mise's npm installer, aube (`mise.toml:18-21`), which keeps its own cache. Read the list as "uv's, mise's with its npm installer's, APM's and prek's, for example".
<!-- SECTION:NOTES:END -->
