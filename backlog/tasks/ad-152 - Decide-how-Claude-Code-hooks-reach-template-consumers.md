---
id: AD-152
title: Decide how Claude Code hooks reach template consumers
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2027-01-01T14:11:17Z'
labels:
  - open-question
milestone: m-6
dependencies:
  - AD-215
references:
  - docs/high-level-design.md:271-273
  - docs/high-level-design.md:220
  - README.md:50
  - copier-python:docs/high-level-design.md:106
priority: medium
type: decision
performer: human
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
agentic_development's HLD says consumers that install the skills package with APM don't get the subagent-notes hooks (APM merges hooks into `.config/<template>/.claude/settings.json`, where Claude Code doesn't look) and that the process component's gates-and-hooks leaf will settle delivery for both skill hooks and commit gates. Until then consumers add the hook entries by hand from `skills/session-wrap-up/references/subagent-notes-hooks.md`. Decide the delivery route (template-rendered entries in the repo-owned `.claude/settings.json`, APM hook integration, or another) from the options AD-215's design presents, since copier-python's work depends on it. Whatever the route, the process still runs where a repo's own hooks are forbidden (docs/decisions/process-component.md). Done when the gates-and-hooks leaf records the ruling.

**Why it matters:** Unblocks the template delivering subagent-notes hooks and later commit gates.

**Why the developer:** a design decision with rejected alternatives already listed
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-30 (AD-580 delivery review): only template repos miss the hooks. In a repo that installs the package from its own root `apm.yml`, `apm install` (0.35.1 and 0.36.1) adds the subagent-notes hooks to `.claude/settings.json`, copies their script under `.claude/hooks/agentic_development/` and writes `.claude/apm-hooks.json`. That last file must be committed with the other two: without it, `apm install` in a fresh clone doesn't recognise the committed entries and adds all seven again, once (harmless, but it leaves `.claude/settings.json` modified). So the design of AD-215 covers a consumer that already has them, and a template that adds entries of its own must not break one. When this is ruled, also correct "for example by APM" under By hand in `skills/session-wrap-up/references/subagent-notes-hooks.md`, and the statement in AD-215 that APM consumers get none.

2027-01-01: the developer ruled on the skill-hooks half. Hooks that belong to a skill ship in the folder of that skill as a skills-folder plugin, on conditions still to be tested, and the template adds no entries to .claude/settings.json for them, cloud sessions included. AD-584, which builds it, holds the whole ruling. What stays open here is how commit gates reach consumers, with AD-215.
<!-- SECTION:NOTES:END -->
