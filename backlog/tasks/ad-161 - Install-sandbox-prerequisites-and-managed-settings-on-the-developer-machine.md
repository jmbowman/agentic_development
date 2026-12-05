---
id: AD-161
title: Install sandbox prerequisites and managed settings on the developer machine
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
  - prior-art
  - global
milestone: m-6
dependencies:
  - AD-143
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#13.
    Enforcement and its calibration
  - docs/decisions/settings-tiers.md
priority: medium
type: chore
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Install bubblewrap and socat for the Linux sandbox, and put the non-negotiable keys that name no path (no unsandboxed escape, fail if unavailable) in the managed settings file, mirrored in user settings, as the settings-tiers decision (docs/decisions/settings-tiers.md) rules. The write-deny on gate state waits for AD-160, which chooses the gate-state path and records which tier honours each key; AD-418 places it and adjusts the rest. Add the install step to the repo's setup task if the repo carries it. Done when a session reports the sandbox active.

**Why it matters:** Prerequisite for testing protected paths on Linux.

**Why the developer:** machine-level configuration and package installs on the developer's machine
<!-- SECTION:DESCRIPTION:END -->
