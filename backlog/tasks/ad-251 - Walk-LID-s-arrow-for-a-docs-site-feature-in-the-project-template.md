---
id: AD-251
title: Walk LID's arrow for a docs-site feature in the project template
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
  - issue
milestone: m-8
dependencies:
  - AD-257
references:
  - https://github.com/jmbowman/agentic_development/issues/54
  - docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md
  - docs/prior-art/2026-10-23-progressive-disclosure-knowledge-base.md
  - docs/wiki/mdbook-pagefind.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #54 task 1: HLD, then LLD, then EARS for a browsable static docs site for every generated project (mdBook base, Pagefind search replacing built-in search, mdbook-frontmatter-render, a small custom preprocessor for backlinks, graph and previews). Inputs: docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md, the progressive-disclosure note, and the AD-252 spike's setup and caveats in docs/wiki/mdbook-pagefind.md (Pagefind as a second mdBook output, the sub-path and 404 `site-url` config, the crate-only frontmatter-render install). Include the comment's additions: mdbook-mermaid, a merman lint CI step and diagram authoring guidance. Stops for developer review at each phase.

**Why it matters:** Makes agent-written notes readable and searchable.

**Why an agent:** LID design drafting with developer review at stops
<!-- SECTION:DESCRIPTION:END -->
