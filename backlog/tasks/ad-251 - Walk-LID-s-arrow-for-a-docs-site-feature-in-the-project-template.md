---
id: AD-251
title: Walk LID's arrow for a docs-site feature in the project template
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-09T01:03:03Z'
labels:
  - issue
milestone: m-8
dependencies:
  - AD-257
  - AD-460
references:
  - https://github.com/jmbowman/agentic_development/issues/54
  - docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md
  - docs/prior-art/2026-10-23-progressive-disclosure-knowledge-base.md
  - docs/wiki/mdbook-pagefind.md
  - docs/wiki/mdbook-graph-preprocessor.md
  - docs/prior-art/2026-11-19-generated-views-over-markdown.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #54 task 1: HLD, then LLD, then EARS for a browsable static docs site for every generated project (mdBook base, Pagefind search replacing built-in search, mdbook-frontmatter-render, a small custom preprocessor for backlinks, graph and previews). Inputs: docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md, the progressive-disclosure note, and the AD-252 spike's setup and caveats in docs/wiki/mdbook-pagefind.md (Pagefind as a second mdBook output, the sub-path and 404 `site-url` config, the crate-only frontmatter-render install), and the AD-253 spike's design and caveats in docs/wiki/mdbook-graph-preprocessor.md (a Rust preprocessor run before frontmatter-render, graph data inside the graph page, D3 kept off other pages, links to `README.md` broken by mdBook, and how projects install the preprocessor). The design also settles whether AD-326's view tool (docs/prior-art/2026-11-19-generated-views-over-markdown.md) runs as a second preprocessor or inside the graph one, and, if separate, its order against the graph preprocessor, which decides whether generated links reach the graph and backlinks. Two presentation points from trying the spike: the frontmatter ribbon reads better at the bottom of the page than before the first paragraph (docs/wiki/mdbook-pagefind.md, The frontmatter ribbon at the bottom), and Pagefind's search results need styling work to fit mdBook's look. The graph view's design waits on AD-460's search for what makes such views useful. Include the comment's additions: mdbook-mermaid, a merman lint CI step and diagram authoring guidance. Stops for developer review at each phase.

**Why it matters:** Makes agent-written notes readable and searchable.

**Why an agent:** LID design drafting with developer review at stops
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: ab0479fc-3bbf-43b2-bbc5-3fb2097448e8
created: 2026-12-09T01:03:02Z

---

At AD-253's intake (2026-12-06) the developer said they want the docs-site tooling in Rust, so that the whole site can be regenerated often without worrying about build time. The spike took Rust from the start; see docs/wiki/mdbook-graph-preprocessor.md for the crate reuse that also favours it.

---
<!-- COMMENTS:END -->
