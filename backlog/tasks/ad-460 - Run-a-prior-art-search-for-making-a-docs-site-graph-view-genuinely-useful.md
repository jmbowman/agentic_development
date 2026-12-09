---
id: AD-460
title: Run a prior-art search for making a docs-site graph view genuinely useful
status: To Do
assignee: []
created_date: '2026-12-08T13:16:08Z'
labels:
  - loose-end
milestone: m-8
dependencies: []
references:
  - docs/wiki/mdbook-graph-preprocessor.md
  - docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md
priority: medium
type: search
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: ab0479fc-3bbf-43b2-bbc5-3fb2097448e8
    role: created
    date: '2026-12-08'
ordinal: 98000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-253 spike built a whole-site graph view (docs/wiki/mdbook-graph-preprocessor.md): it works and looks good, but the developer has rarely found such views useful in practice, and suspects a design that is. Before AD-251 designs the docs site's graph view and AD-453 builds it, search tools and published research for graph or link views that help readers navigate and maintain a knowledge base or design docs, rather than only decorate it. Candidate directions to test, not assume: local neighbourhood graphs, typed or filtered edges (such as the HLD, LLD, spec and task arrow of intent), views answering a question (orphans, stale pages, unreviewed links), and evidence on whether readers use graph views at all. Use the prior-art-search skill and save a dated note.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A dated prior-art note in docs/prior-art/ classifies the candidates and states which graph-view designs to carry into AD-251, or that none is worth building
<!-- AC:END -->
