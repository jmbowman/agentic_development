---
id: AD-208
title: Add Claude Code deny rule and CLAUDE.md excludes for reference clones
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-25T08:00:44Z'
labels:
  - prior-art
milestone: m-6
dependencies:
  - AD-150
  - AD-204
references:
  - docs/prior-art/2026-11-06-agent-reference-clones.md#Verdict
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Commit Claude Code settings in the template: `claudeMdExcludes` for `**/.reference-repos/**` as a second layer, an `Edit(/.reference-repos/repos/**)` deny rule (also covers Write), and optionally `safe.bareRepository=explicit` through the settings env so git ignores bare repositories planted inside a clone. Test each (see the 'Run the unverified reference-clone checks' item).

**Why it matters:** Stops edits to and instruction loading from clones.

**Why an agent:** settings edits
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code 7c0f265b-ac7e-4ca9-8361-438d90cc7643
created: 2026-12-25T08:00:44Z

---

Per Claude Code's docs (read 2026-12-25, not run), the `Edit` deny rule joins the sandbox's `denyWrite` list, so where sandboxing is on it blocks the setup task's writes to the clones as well as the refresh task's, whatever tool makes the clones. `sandbox.excludedCommands` has limits as the way out. Claude Code ignores a repo's entries when managed settings turn the sandbox on and also set `allowUnsandboxedCommands: false` or `allowManagedDomainsOnly: true`; AD-160 plans to remove the unsandboxed escape. A call that contains a `cd`, a command substitution or a redirect stays sandboxed even when an entry matches it.

---
<!-- COMMENTS:END -->
