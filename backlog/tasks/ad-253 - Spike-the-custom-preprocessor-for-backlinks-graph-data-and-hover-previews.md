---
id: AD-253
title: Spike the custom preprocessor for backlinks, graph data and hover previews
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-07T03:18:40Z'
labels:
  - issue
milestone: m-8
dependencies:
  - AD-252
references:
  - https://github.com/jmbowman/agentic_development/issues/54
  - docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md
  - docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md#Verdict
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: ab0479fc-3bbf-43b2-bbc5-3fb2097448e8
    role: worked
    date: '2026-12-06'
  - agent: claude-code
    id: ab0479fc-3bbf-43b2-bbc5-3fb2097448e8
    role: finished
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #54 task 3: build a small mdBook preprocessor (any language) producing backlinks, graph.json with a graph-view script and hover previews, borrowing from mkdocs-backlinks-section-plugin, mkdocs-network-graph-plugin and Quartz. It also emits Pagefind filter markup (`data-pagefind-filter`) from each page's frontmatter, such as `type` and `tags`, since mdbook-frontmatter-render emits none (docs/wiki/mdbook-pagefind.md, Filters need a preprocessor). That needs the frontmatter before `preprocessor.frontmatter` replaces it with the ribbon: run with `before = ["frontmatter"]`, or parse the YAML from the source files. This work counts against the size limit. Re-rank against the ProperDocs/MaterialX runner-up if it grows beyond a small preprocessor and a few hundred lines of JavaScript.

**Why it matters:** Provides the knowledge-graph features mdBook lacks.

**Why an agent:** spike with a stated size limit
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Spike built in tmp/mdbook-graph-spike/ (gitignored): a Rust preprocessor (mdbook-graph) plus graph.js and preview.js, on a copy of the whole docs/ tree (126 pages, 131 in the book with the samples) and a synthetic 3000-page book. 13 Playwright checks pass under a sub-path. The spike code is a local reference only; AD-453 builds the real thing. Findings written up as docs/wiki/mdbook-graph-preprocessor.md; prior-art note, mdbook-pagefind page, README, AD-251, AD-254, AD-257, AD-326, AD-382, AD-384 and the copier-python wiring draft updated; AD-448, AD-449 and AD-453 created. Review waves 1-4 done (rows in docs/review-log/2026-12-06-docs-site.md); wave 4 accepted nothing.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Spiked the custom docs-site preprocessor and wrote the result up as docs/wiki/mdbook-graph-preprocessor.md. A Rust mdBook preprocessor (257 lines, run before mdbook-frontmatter-render) adds backlinks, Pagefind filter markup from frontmatter (type, tags) and graph data inside a graph page; graph.js (65 lines, vendored D3 7.9.0) and preview.js (80 lines, Quartz-style popovers) do the rest. Verified on the whole docs/ tree (131 pages, 205 links) under a /agentic_development/ sub-path with 13 Playwright checks, during mdbook serve, and on a synthetic 3000-page book (preprocessor 0.43 s; mdBook rendering dominates the 23-30 s build). The size is well under the prior-art re-rank threshold, for AD-257 to weigh. Also corrected the prior-art note (Verdict, shortlist, install row, scenario 2, refresh trigger), the mdbook-pagefind page (index.md intro, since mdBook breaks links to README.md), the README, and tasks AD-251, AD-254, AD-257, AD-326, AD-382, AD-384 and the copier-python wiring draft; created AD-448 and AD-449 (mdBook feedback) and AD-453 (build it for real). At the delivery checkpoint the developer asked for Quartz links, a search task on making graph views useful (AD-460, which AD-251 now waits on), and a tried CSS recipe moving the frontmatter ribbon to the bottom of the page (docs/wiki/mdbook-pagefind.md). Six review waves in all; the last accepted nothing. Risks: the spike code stays in gitignored tmp/ only; not tried on macOS, Windows, arm64, a real Pages deploy, touch or keyboard previews; mdbook-structured-core has no license file.
<!-- SECTION:FINAL_SUMMARY:END -->
