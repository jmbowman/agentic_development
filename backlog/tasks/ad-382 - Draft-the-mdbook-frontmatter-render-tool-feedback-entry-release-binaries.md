---
id: AD-382
title: Draft the mdbook-frontmatter-render tool-feedback entry (release binaries)
status: To Do
assignee: []
created_date: '2026-11-30T12:56:58Z'
labels:
  - tool-feedback
  - upstream
  - loose-end
milestone: m-9
dependencies: []
references:
  - docs/wiki/mdbook-pagefind.md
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
mdbook-frontmatter-render (github.com/OptimalCNC/mdbook-frontmatter) publishes only a crate in its GitHub releases, so anyone without a Rust toolchain must build it. The docs-site setup in `docs/wiki/mdbook-pagefind.md` therefore needs Rust or a cache in CI. Its release workflow already attaches files to each release, so adding built binaries, usable by cargo-binstall and mise, would be a small change. Check its issues first. Then add `docs/tool-feedback/mdbook-frontmatter-render.md` proposing release binaries, and list it in `docs/tool-feedback/README.md`.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 `docs/tool-feedback/mdbook-frontmatter-render.md` records the request with its evidence, or the task's notes say why it's already raised or declined upstream
- [ ] #2 `docs/tool-feedback/README.md` lists the page
<!-- AC:END -->
