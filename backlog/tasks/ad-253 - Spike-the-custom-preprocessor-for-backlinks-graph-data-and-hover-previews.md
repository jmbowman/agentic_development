---
id: AD-253
title: Spike the custom preprocessor for backlinks, graph data and hover previews
status: To Do
assignee: []
created_date: '2026-11-16'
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
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #54 task 3: build a small mdBook preprocessor (any language) producing backlinks, graph.json with a graph-view script and hover previews, borrowing from mkdocs-backlinks-section-plugin, mkdocs-network-graph-plugin and Quartz. It also emits Pagefind filter markup (`data-pagefind-filter`) from each page's frontmatter, such as `type` and `tags`, since mdbook-frontmatter-render emits none (docs/wiki/mdbook-pagefind.md, Filters need a preprocessor). That needs the frontmatter before `preprocessor.frontmatter` replaces it with the ribbon: run with `before = ["frontmatter"]`, or parse the YAML from the source files. This work counts against the size limit. Re-rank against the ProperDocs/MaterialX runner-up if it grows beyond a small preprocessor and a few hundred lines of JavaScript.

**Why it matters:** Provides the knowledge-graph features mdBook lacks.

**Why an agent:** spike with a stated size limit
<!-- SECTION:DESCRIPTION:END -->
