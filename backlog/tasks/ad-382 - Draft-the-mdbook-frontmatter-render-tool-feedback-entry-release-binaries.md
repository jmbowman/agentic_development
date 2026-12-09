---
id: AD-382
title: Draft the mdbook-frontmatter-render tool-feedback entry (release binaries)
status: To Do
assignee: []
created_date: '2026-11-30T12:56:58Z'
updated_date: '2026-12-07T02:57:35Z'
labels:
  - tool-feedback
  - upstream
  - loose-end
milestone: m-9
dependencies: []
references:
  - docs/wiki/mdbook-pagefind.md
  - docs/wiki/mdbook-graph-preprocessor.md
priority: low
type: upstream
ordinal: 62000
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: c8e7e976-94d3-476a-8105-6b60df18c5b2
    role: created
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
mdbook-frontmatter-render (github.com/OptimalCNC/mdbook-frontmatter) publishes only a crate in its GitHub releases, so anyone without a Rust toolchain must build it. The docs-site setup in `docs/wiki/mdbook-pagefind.md` therefore needs Rust or a cache in CI. Its release workflow already attaches files to each release, so adding built binaries, usable by cargo-binstall and mise, would be a small change. Check its issues first. Then add `docs/tool-feedback/mdbook-frontmatter-render.md` proposing release binaries, and list it in `docs/tool-feedback/README.md`. The same entry should note that its dependency `mdbook-structured-core` (github.com/OptimalCNC/mdbook-structured, same maintainers) declares MIT in `Cargo.toml` but has no license file in its crate or repository (docs/wiki/mdbook-graph-preprocessor.md, Things to know), and propose adding one.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 `docs/tool-feedback/mdbook-frontmatter-render.md` records each request (release binaries, and the dependency's license file) with its evidence, or the task's notes say why one is already raised or declined upstream
- [ ] #2 `docs/tool-feedback/README.md` lists the page
<!-- AC:END -->
