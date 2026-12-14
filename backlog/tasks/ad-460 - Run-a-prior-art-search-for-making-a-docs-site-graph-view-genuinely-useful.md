---
id: AD-460
title: Run a prior-art search for making a docs-site graph view genuinely useful
status: Done
assignee: []
created_date: '2026-12-08T13:16:08Z'
updated_date: '2026-12-09T13:56:08Z'
labels:
  - loose-end
milestone: m-8
dependencies: []
references:
  - docs/wiki/mdbook-graph-preprocessor.md
  - docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md
  - docs/prior-art/2026-12-09-useful-docs-site-graph-views.md
priority: medium
type: search
ordinal: 98000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: ab0479fc-3bbf-43b2-bbc5-3fb2097448e8
    role: created
    date: '2026-12-08'
  - agent: claude-code
    id: 786845d7-ef32-4b71-b4e6-122a29991978
    role: finished
    date: '2026-12-09'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-253 spike built a whole-site graph view (docs/wiki/mdbook-graph-preprocessor.md): it works and looks good, but the developer has rarely found such views useful in practice, and suspects a design that is. Before AD-251 designs the docs site's graph view and AD-453 builds it, search tools and published research for graph or link views that help readers navigate and maintain a knowledge base or design docs, rather than only decorate it. Candidate directions to test, not assume: local neighbourhood graphs, typed or filtered edges (such as the HLD, LLD, spec and task arrow of intent), views answering a question (orphans, stale pages, unreviewed links), and evidence on whether readers use graph views at all. Use the prior-art-search skill and save a dated note.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A dated prior-art note in docs/prior-art/ classifies the candidates and states which graph-view designs to carry into AD-251, or that none is worth building
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Ran the prior-art search at full method: 10 software rounds (reaching the cap while still adding look-alike tools) and 10 literature rounds (stopped when round 10 added nothing), 95 papers. Saved docs/prior-art/2026-12-09-useful-docs-site-graph-views.md. Verdict: build on the docs-site preprocessor with a docs-health page and a one-hop neighbourhood view over its own body-link edges, and a Related section combining those links with page-text similarity (its route left to AD-251); link lists labelled by kind in readers' words; no whole-site force graph by default; navigation stays curated; matlatl named as the fallback for maintenance analysis. Finalists verified in source. The OKF question raised mid-search became AD-476; route fixes for the skill became AD-477. Reviewed in the review loop recorded in docs/review-log.
<!-- SECTION:FINAL_SUMMARY:END -->
