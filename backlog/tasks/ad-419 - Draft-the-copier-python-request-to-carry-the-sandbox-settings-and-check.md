---
id: AD-419
title: Draft the copier-python request to carry the sandbox settings and check
status: To Do
assignee: []
created_date: '2026-12-05T00:44:52Z'
labels: []
milestone: m-6
dependencies:
  - AD-160
  - AD-152
references:
  - docs/decisions/settings-tiers.md
priority: low
type: docs
ordinal: 88000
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
The settings-tiers decision (docs/decisions/settings-tiers.md) obligates the template, as well as this repo, to carry the portable sandbox parts: the sandbox switch, the protected gate-state path, the permission denies and a SessionStart check that reports when the sandbox is not active or a non-negotiable key is missing. AD-160 builds and tests them here, and its tier record says which keys a repo file can hold. Once it is done, write an outbox draft for copier-python asking the template to carry those parts as AD-160 placed them, citing the decision and AD-160's fixtures. The request carries the SessionStart check, and any settings entries, by the route AD-152 records for delivering hooks to consumer repos.
<!-- SECTION:DESCRIPTION:END -->
