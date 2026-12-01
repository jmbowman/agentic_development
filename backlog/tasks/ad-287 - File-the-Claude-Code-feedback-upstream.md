---
id: AD-287
title: File the Claude Code feedback upstream
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-01T04:31:27Z'
labels:
  - tool-feedback
  - upstream
milestone: m-9
dependencies:
  - AD-286
references:
  - docs/tool-feedback/claude-code.md
  - docs/prior-art/2026-11-11-subagent-process-notes.md#Probe of the platform
priority: medium
type: upstream
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 6faee248-a06c-4571-af3c-1b0fbcadae67
    role: created
    date: '2026-11-13'
  - agent: claude-code
    id: da2581da-380d-47f8-8550-ee00c4dcc713
    role: worked
    date: '2026-11-13'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
After approving the drafts, raise the four SubagentStop and agent-ID items on anthropics/claude-code (new issues; #85917 is closed and locked). Outward-facing action in the developer's name. Done when the issues exist and docs/tool-feedback/claude-code.md records them. The tool-feedback README says upstream issues for a tool are held until local use works end to end, so confirm that condition with the developer.

**Why it matters:** Could remove the need for the hooks' fallbacks.

**Why the developer:** outward-facing action in the developer's name
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 27e13044-1d02-40c4-90d7-0134d1214b1d
created: 2026-11-24T00:01:00Z

---

Entry 5 (a hook's "ask" prompt doesn't show its reason) joins the items to file, once AD-286 drafts it.

---

author: 4893bfe0-4058-40e5-8565-5a2bc470255e
created: 2026-12-01T04:31:27Z

---

Entry 6 (the hand-back reminder asks a resumed subagent for its "full report") joins the items to file once AD-286 drafts it; it may go as a comment on anthropics/claude-code#105304.

---
<!-- COMMENTS:END -->
