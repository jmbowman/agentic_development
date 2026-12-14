---
title: Wire the docs-site pieces into the template (mise, build tasks, auto-rebuild)
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
- issue
references:
- https://github.com/jmbowman/agentic_development/issues/54
- docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: L
external_blockers:
- github.com/jmbowman/agentic_development#AD-251
- github.com/jmbowman/agentic_development#AD-252
- github.com/jmbowman/agentic_development#AD-257
- github.com/jmbowman/agentic_development#AD-453
priority_set_by: agent
target: github.com/jmbowman/copier-python
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #54 task 4: pin tools for Renovate (mdBook via aqua; Pagefind via github: or pipx:; mdbook-frontmatter-render publishes no release binaries, only a crate, so CI builds it with a Rust toolchain, or restores it from a cache, even through mise's cargo: backend, and Renovate updates through cargo: are untried: see https://github.com/jmbowman/agentic_development/blob/main/docs/wiki/mdbook-pagefind.md#installing-the-tools; the custom graph preprocessor is also a Rust program with the same install question, though its views are written at build time, with no vendored D3 in the default design or in the optional overview (https://github.com/jmbowman/agentic_development/blob/main/docs/prior-art/2026-12-09-useful-docs-site-graph-views.md): see https://github.com/jmbowman/agentic_development/blob/main/docs/wiki/mdbook-graph-preprocessor.md), add a mise build/serve task, GitHub Pages publishing, an automatic rebuild after agent batches that change content, plus mdbook-mermaid and a CI merman lint. This is template work, so it belongs in copier-python. Done means a generated project builds the site with one command.

**Why it matters:** Every generated project gets the same browsable docs.

**Why an agent:** template and CI wiring after the design

**Filed by:** an agent session in agentic_development, 2026-11-16. The receiving repo sets its id and priority.
<!-- SECTION:DESCRIPTION:END -->
