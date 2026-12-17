---
id: AD-509
title: Repoint this repo at the site leaf's new home
status: To Do
assignee: []
created_date: '2026-12-15T07:06:01Z'
labels:
  - loose-end
milestone: m-8
dependencies:
  - AD-251
external_blockers:
  - copier-python/wire-the-docs-site-pieces-into-the-template-mise-build-tasks
priority: low
type: chore
ordinal: 118000
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
    role: created
    date: '2026-12-15'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
When copier-python reports the site LLD and its KB-SITE specs adopted into its design tree (the wiring draft copier-python/wire-the-docs-site-pieces-into-the-template-mise-build-tasks; the rule in docs/intent/knowledge-base/knowledge-base-design.md, Where the pieces live), link that home from the sub-HLD's Where the pieces live table, remove docs/intent/knowledge-base/site/ and KB-PAGE-012 here, repoint every inbound link to the site leaf (the pages design and the sub-HLD today), and update the HLD's Components row. If AD-326 places the view preprocessor outside this repo, KB-PAGE-009, KB-PAGE-023 and KB-PAGE-024 move with its design in the same way.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 No file in this repo links to docs/intent/knowledge-base/site/, and the sub-HLD links the leaf's new home
- [ ] #2 mise run check passes
<!-- AC:END -->
