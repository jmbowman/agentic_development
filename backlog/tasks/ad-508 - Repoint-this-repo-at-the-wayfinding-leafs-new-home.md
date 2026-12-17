---
id: AD-508
title: Repoint this repo at the wayfinding leaf's new home
status: To Do
assignee: []
created_date: '2026-12-15T07:06:00Z'
labels:
  - loose-end
milestone: m-8
dependencies:
  - AD-505
external_blockers:
  - mdbook-wayfinding/move-the-wayfinding-design-into-this-repository
priority: low
type: chore
ordinal: 117000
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
When the wayfinding LLD and its KB-WAY specs have moved to the mdbook-wayfinding repository (AD-453; the rule in docs/intent/knowledge-base/knowledge-base-design.md, Where the pieces live), link the new home from the sub-HLD's Where the pieces live table, remove docs/intent/knowledge-base/wayfinding/ here, repoint every inbound link to it (grep -rn 'wayfinding/wayfinding-' docs backlog skills: today docs/wiki/mdbook-graph-preprocessor.md, docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md, docs/prior-art/2026-12-14-related-pages-text-similarity.md and the sub-HLD), and update the HLD's Components row for the knowledge base.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 No file in this repo links to docs/intent/knowledge-base/wayfinding/, and the sub-HLD links the leaf's new home
- [ ] #2 mise run check passes
<!-- AC:END -->
