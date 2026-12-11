---
id: AD-160
title: Build the sandbox baseline settings and attack fixtures for gate state
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-10T13:12:40Z'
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
