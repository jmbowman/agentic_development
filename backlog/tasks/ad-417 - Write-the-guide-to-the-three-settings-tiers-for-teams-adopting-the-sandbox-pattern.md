---
id: AD-417
title: >-
  Write the guide to the three settings tiers for teams adopting the sandbox
  pattern
status: To Do
assignee: []
created_date: '2026-12-05T00:38:36Z'
labels: []
milestone: m-6
dependencies:
  - AD-160
  - AD-418
priority: low
type: docs
ordinal: 86000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2fa720f4-077d-48bd-951c-cea33604fab4
    role: created
    date: '2026-12-04'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The settings-tiers decision (docs/decisions/settings-tiers.md) places the sandbox and permission keys across managed settings, user settings and the repo, each where the sandbox baseline's fixtures show it is honoured, and obligates a guide for teams that adopt the pattern. Write it as a docs/wiki page once AD-160 has recorded which tier honours each key: what goes in the managed file and why, the user-settings mirror as a fallback, what the repo and template carry, how to check a machine (the SessionStart report), and which platforms it was tried on, with each platform's notes kept apart.
<!-- SECTION:DESCRIPTION:END -->
