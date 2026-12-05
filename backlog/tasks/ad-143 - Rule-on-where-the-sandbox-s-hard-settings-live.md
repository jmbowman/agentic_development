---
id: AD-143
title: Rule on where the sandbox's hard settings live
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-05T00:53:37Z'
labels:
  - open-question
  - global
milestone: m-6
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#Tensions
    and open questions for the developer
  - docs/decisions/settings-tiers.md
priority: high
type: decision
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2fa720f4-077d-48bd-951c-cea33604fab4
    role: finished
    date: '2026-12-04'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Synthesis Decision 9: the repo (and template) carries the sandbox switch, protected gate-state path, permission denies and a SessionStart check that reports when the sandbox is off, while the non-negotiable keys (no unsandboxed escape, fail if unavailable, write-deny on gate state) go in managed settings on the developer's machines, or user settings if managed is impractical. The developer chooses.

**Why it matters:** Needed before the sandbox baseline slice can be finished.

**Why the developer:** concerns the developer's machine-level configuration
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Ruled: use all three settings tiers, each key where it is honoured; recorded in docs/decisions/settings-tiers.md and linked from the HLD's Key Design Decisions. Managed settings hold the non-negotiable keys (no unsandboxed escape, fail if unavailable, write-deny on gate state) and are their authority; user settings mirror them as a fallback; the repo and template carry the sandbox switch, the protected gate-state path, the permission denies and a SessionStart check. The developer chose all three tiers so an undocumented limit at one tier can't strand a key. Cascade: AD-161 installs the prerequisites and the path-free non-negotiable keys in the managed file and the user mirror; AD-160's fixtures record which tier honours each key (the developer runs the machine-tier cases) and its SessionStart check reports a missing key; AD-418 adds the gate-state write-deny and moves keys per AD-160's tier record; AD-419 drafts the copier-python request to carry the portable parts, after AD-152; AD-417 writes the guide for adopting teams. Risk: two machine files to keep in step, and the tier tests must be rerun on Claude Code updates.
<!-- SECTION:FINAL_SUMMARY:END -->
