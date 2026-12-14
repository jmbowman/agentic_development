---
id: AD-258
title: Write the authoring rules file for knowledge pages
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-14T03:31:12Z'
labels:
  - prior-art
milestone: m-8
dependencies:
  - AD-251
references:
  - docs/prior-art/2026-10-23-progressive-disclosure-knowledge-base.md#Verdict
  - >-
    docs/prior-art/2026-10-23-progressive-disclosure-knowledge-base.md#Limitations
    checked in source
  - https://github.com/jmbowman/agentic_development/issues/166
  - docs/prior-art/2026-12-06-shared-guidance-delivery.md
  - >-
    backlog/tasks/ad-476 -
    Decide-whether-the-docs-sites-Markdown-should-conform-to-the-Open-Knowledge-Format.md
priority: medium
type: docs
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Write one rules file that each repo's agent instructions point to, covering the knowledge-base page conventions: Diataxis-style content types and one purpose per page (adapted from developer-docs-framework), seiso's one-home-per-fact and no-narration rules, LID's current-intent rule, a page-size budget, a one-line description and an overview page per area. Each rule should map to a lint check where one exists, so a lint failure points at a rule. Done when the file exists and is referenced from AGENTS.md. This maps how many of the framework's 27 rules map to seiso or Vale, which the note lists as design work.

**Why it matters:** Gives agents one checkable contract for writing knowledge pages.

**Why an agent:** Drafting a rules doc from named sources; developer reviews
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-372's ruling (docs/decisions/process-component.md, Question 4) amended HLD tenet 9: committed instructions live in the project's AGENTS.md and in rule files that load by default, such as those a template ships at a pinned version, that AGENTS.md points to. So this file can be a rule file under .claude/rules/ as well as a file AGENTS.md references. This task's done criterion is this repo's file only, which doesn't wait. A template-shipped rule set chooses its own packaging: if this file is later shipped to rendered repos on the `delivery-loop` skill's route (rule files inside the owning skill, reached through a directory link under .claude/rules/), that delivery is its own task and depends on the `delivery-loop` first slice (AD-486).

2026-12-13: AD-476 ruled that docs/ pages carry an Open Knowledge Format type and description in their frontmatter. The rules file requires both fields and links to AD-251's design for the type values, which are chosen there together with these content types and seiso's kind (AD-259). This overrides the 2026-10-23 knowledge-base note's 'without requiring OKF's type'.

2026-12-13 (AD-460 review, wave 11): AD-251's design owns the one page taxonomy, so this task's content types are the type values that design chooses, with Diataxis as an input to it rather than a separate choice here; hence the dependency on AD-251.
<!-- SECTION:NOTES:END -->
