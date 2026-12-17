---
id: AD-258
title: Write the authoring rules file for knowledge pages
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-15T05:26:00Z'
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

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A text test of the rules file in tests/, run by mise run check, cites the specs the file states (KB-PAGE-007, KB-PAGE-008, KB-PAGE-010, KB-PAGE-014, KB-PAGE-015 and KB-PAGE-018 to KB-PAGE-020) and checks that the file states each
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-372's ruling (docs/decisions/process-component.md, Question 4) amended HLD tenet 9: committed instructions live in the project's AGENTS.md and in rule files that load by default, such as those a template ships at a pinned version, that AGENTS.md points to. So this file can be a rule file under .claude/rules/ as well as a file AGENTS.md references. This task's done criterion is this repo's file only, which doesn't wait. A template-shipped rule set chooses its own packaging: if this file is later shipped to rendered repos on the `delivery-loop` skill's route (rule files inside the owning skill, reached through a directory link under .claude/rules/), that delivery is its own task and depends on the `delivery-loop` first slice (AD-486).

2026-12-13: AD-476 ruled that docs/ pages carry an Open Knowledge Format type and description in their frontmatter. The rules file requires both fields and links to AD-251's design for the type values, which are chosen there together with these content types and seiso's kind (AD-259). This overrides the 2026-10-23 knowledge-base note's 'without requiring OKF's type'.

2026-12-13 (AD-460 review, wave 11): AD-251's design owns the one page taxonomy, so this task's content types are the type values that design chooses, with Diataxis as an input to it rather than a separate choice here; hence the dependency on AD-251.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T04:45:14Z

---

AD-251's pages design (docs/intent/knowledge-base/pages/) gives this file its content types: the nine kinds with each one's reader question (KB-PAGE-008), the rule to give every new docs/ page a type, a description and a SUMMARY.md entry (KB-PAGE-010), to keep them true after edits (KB-PAGE-015), and the diagram guidance from issue #54's comment (KB-PAGE-014). Diátaxis's types are folded into those kinds.

---

author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T05:02:37Z

---

The rules file also states these standing rules from AD-251's pages specs, which no check enforces or which bind every new page, not only the ones AD-502 backfills: no page named index.md or log.md (KB-PAGE-016), nor CONTRIBUTING.md, LICENSE.md, CHANGELOG.md or SUMMARY.md in any letter case and any folder (the book's own docs/SUMMARY.md aside), which mdbook-lint's SUMMARY.md check can't see (KB-PAGE-021); a review date goes in stale_after and no other key (KB-PAGE-018); status: draft while a page is still being written (KB-PAGE-019); x-wayfinding-standalone: true on a page meant to stand alone (KB-PAGE-020). Its list of kinds is the pages design's, none of which shares a value with a task category (KB-PAGE-007).

---
<!-- COMMENTS:END -->
