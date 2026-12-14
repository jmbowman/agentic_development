---
id: AD-251
title: Walk LID's arrow for a docs-site feature in the project template
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-14T04:32:09Z'
labels:
  - issue
milestone: m-8
dependencies:
  - AD-257
  - AD-460
  - AD-476
references:
  - docs/prior-art/2026-12-09-useful-docs-site-graph-views.md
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
Issue #54 task 1: HLD, then LLD, then EARS for a browsable static docs site for every generated project (mdBook base, Pagefind search replacing built-in search, mdbook-frontmatter-render, a small custom preprocessor for backlinks, graph and previews). Inputs: docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md, the progressive-disclosure note, and the AD-252 spike's setup and caveats in docs/wiki/mdbook-pagefind.md (Pagefind as a second mdBook output, the sub-path and 404 `site-url` config, the crate-only frontmatter-render install), and the AD-253 spike's design and caveats in docs/wiki/mdbook-graph-preprocessor.md (a Rust preprocessor run before frontmatter-render, graph data inside the graph page, D3 kept off other pages, links to `README.md` broken by mdBook, and how projects install the preprocessor). The design also settles whether AD-326's view tool (docs/prior-art/2026-11-19-generated-views-over-markdown.md) runs as a second preprocessor or inside the graph one, and, if separate, its order against the graph preprocessor, which decides whether generated links reach the graph and backlinks. Two presentation points from trying the spike: the frontmatter ribbon reads better at the bottom of the page than before the first paragraph (docs/wiki/mdbook-pagefind.md, The frontmatter ribbon at the bottom), and Pagefind's search results need styling work to fit mdBook's look. The graph and link views follow AD-460's verdict (docs/prior-art/2026-12-09-useful-docs-site-graph-views.md): a docs-health page and a one-hop neighbourhood view built from the preprocessor's own body-link edges, a Related section that combines those links with page-text similarity (whose route, own code, a crate or the search index, this task searches for and decides, along with whether the no-cut-off rule applies to the text score and its size against the 2026-10-23 note's re-rank trigger), link lists labelled by kind in readers' words, navigation kept curated, and no whole-site force graph by default. AD-476's ruling (its final summary) sets the docs' frontmatter: the Open Knowledge Format bundle is docs/ with backlog/ outside it; docs/ pages carry an OKF `type` and a `description`, whose type values this design chooses from readers' questions without reusing Backlog.md's task categories; OKF's index.md listings, log.md and okf_version are deferred; and task pages join the site as pages a preprocessor generates at build time (AD-326). The design also specifies how existing docs/ pages, and the pages skills and templates write, gain `type` and `description`, and it chooses the one page taxonomy those type values form, which AD-258's rules file then states as its content types (Diataxis is an input here) and which AD-259 maps seiso's `kind` onto, or adopts outright; the backfill and the writer changes are tasked from its EARS. Include the comment's additions: mdbook-mermaid, a merman lint CI step and diagram authoring guidance. Stops for developer review at each phase.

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

author: 786845d7-ef32-4b71-b4e6-122a29991978
created: 2026-12-14T04:32:09Z

---

From the AD-460 review (wave 10): docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md, line 4 ("Already known"), still describes knowledge pages as having optional OKF-style frontmatter. AD-476's ruling supersedes that: docs/ pages carry an OKF type and description. Correct or annotate that line when this design updates the docs-site note's inputs.

---
<!-- COMMENTS:END -->
