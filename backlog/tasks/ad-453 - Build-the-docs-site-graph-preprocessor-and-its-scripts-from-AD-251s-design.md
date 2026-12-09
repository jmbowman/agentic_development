---
id: AD-453
title: Build the docs-site graph preprocessor and its scripts from AD-251's design
status: To Do
assignee: []
created_date: '2026-12-07T03:18:01Z'
labels:
  - loose-end
milestone: m-8
dependencies:
  - AD-251
references:
  - docs/wiki/mdbook-graph-preprocessor.md
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: ab0479fc-3bbf-43b2-bbc5-3fb2097448e8
    role: created
    date: '2026-12-06'
ordinal: 97000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-253 spike built a Rust mdBook preprocessor (backlinks, graph data, Pagefind filter markup) and the graph-view and hover-preview scripts, but its code stays in gitignored tmp/ as a local reference only, and no task builds them for real: AD-251 stops at EARS, and AD-254, AD-326 and the copier-python wiring draft assume a preprocessor to install. Rewrite them test-first from AD-251's EARS, with docs/wiki/mdbook-graph-preprocessor.md as the reference (its Things to know list the spike's known gaps, such as matching the graph marker only as HTML). First check that AD-251's LLD says where the source lives and how it is released; if not, settle that and log it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The preprocessor and scripts are built test-first against AD-251's EARS, with tests covering each spec
- [ ] #2 Where the source lives and how projects install it is recorded in the docs-site LLD
<!-- AC:END -->
