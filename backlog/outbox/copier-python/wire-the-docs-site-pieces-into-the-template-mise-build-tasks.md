---
title: Wire the docs-site pieces into the template (mise, build tasks)
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
- issue
references:
- https://github.com/jmbowman/agentic_development/issues/54
- https://github.com/jmbowman/agentic_development/blob/main/docs/prior-art/2026-10-23-docs-site-search-and-graph-features.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/knowledge-base-design.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/site/site-design.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/site/site-specs.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/pages/pages-design.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/pages/pages-specs.md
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
- github.com/jmbowman/agentic_development#AD-504
priority_set_by: agent
target: github.com/jmbowman/copier-python
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #54 task 4: render the knowledge-base site into generated projects as agentic_development's site design specifies (https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/site/site-design.md and its specs, https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/site/site-specs.md, jmbowman/agentic_development KB-SITE-001 to KB-SITE-031). In short: a book.toml and theme in .config/copier-python/ over docs/, with docs/README.md as the first chapter and create-missing off; preprocessors in the order view preprocessor (built by jmbowman/agentic_development AD-504), index, links, mdbook-wayfinding, mdbook-mermaid; Pagefind as a second output, styled to mdBook's themes; mdbook-wayfinding configured with the kinds of the pages design (https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/pages/pages-design.md; task last, generated-only), required keys type and description, missing-keys warn except in the check build; mise build, serve and check tasks that run each plugin's install step first; merman's lint over every mermaid block in docs/, skipping and listing blocks marked `%% lint-exception: <reason>` and reporting those that now parse; a check failure when the install steps change a tracked file or a named data folder has no README.md; mdbook-lint's MDBOOK rules, with warnings failing the run, MDBOOK005's exclude_readme off and the data folders' record files ignored (KB-SITE-023). Pin every tool to a prebuilt binary through mise so Renovate updates it and no project needs a Rust toolchain: mdBook (aqua), Pagefind, mdbook-wayfinding, mdbook-mermaid, mdbook-lint, merman (github:, merman's release binaries being its merman-cli-* assets; confirm mise's github: backend picks them up) and the view preprocessor (as jmbowman/agentic_development AD-504 releases it; KB-SITE-017), and measure whether merman's lint is fast enough for the commit hook (the site design's Open Question 3). Publishing to GitHub Pages is a per-project choice (Open Question 1); where wired, it deploys the check build's output (KB-SITE-024). The starting docs/ pages the template renders carry type and description (jmbowman/agentic_development KB-PAGE-012, in https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/pages/pages-specs.md), and include a docs-health page: a chapter listed in SUMMARY.md, carrying type: reference, that holds mdbook-wayfinding's health marker (KB-SITE-028). The KB-SITE specs and KB-PAGE-012 constrain what this template renders, so this work's tests are their evidence, and a spec lives in the repo whose tests are its evidence (https://github.com/jmbowman/agentic_development/blob/main/docs/intent/knowledge-base/knowledge-base-design.md, Where the pieces live): adopt the site LLD and those specs into copier-python's design tree, under its own ID conventions, mark them there as this work's tests cover them, and report the new location back to agentic_development, which then links it from its knowledge-base design and removes its site leaf. This is template work, so it belongs in copier-python. Done means a generated project builds and checks the site with one command each.

**Why it matters:** Every generated project gets the same browsable docs.

**Why an agent:** template and CI wiring after the design

**Filed by:** an agent session in agentic_development, 2026-11-16. The receiving repo sets its id and priority.
<!-- SECTION:DESCRIPTION:END -->
