---
id: AD-282
title: File the APM feedback upstream
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-06T04:31:12Z'
labels:
  - tool-feedback
  - upstream
milestone: m-9
dependencies:
  - AD-281
references:
  - docs/tool-feedback/apm.md
  - docs/tool-feedback/apm.md:5
priority: medium
type: upstream
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: a1359d3a-1543-481a-84a6-bac89eb4e6cc
    role: created
    date: '2026-11-16'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
After approving the drafted text, file the issue on github.com/microsoft/apm from docs/tool-feedback/apm.md entry 1 (the 0.33.0-to-0.35.1 deployment-baseline refusal). Filing is an outward-facing action in the developer's name. Done when the issue exists and docs/tool-feedback/apm.md records its URL under 'raised upstream'.

**Why it matters:** Gets the workaround retired when APM fixes it.

**Why the developer:** outward-facing action under the developer's GitHub account
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Also file entry 2, added 2026-12-05 (a frozen install that cannot switch a plugin to a native one advises moving files that do not exist), from the draft AD-281 now writes. Record each issue URL under its own entry.
<!-- SECTION:NOTES:END -->
