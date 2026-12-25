---
id: AD-514
title: Design the copier-agentic-base and copier-rust template layers in the HLD
status: To Do
assignee: []
created_date: '2026-12-17T04:05:17Z'
labels:
  - loose-end
milestone: m-2
dependencies: []
references:
  - AD-251
priority: medium
type: feature
ordinal: 122000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
    role: created
    date: '2026-12-16'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The HLD names layers (one template per concern: python, rust, documentation) but its Components table has only copier-python. mdbook-wayfinding (AD-453) is the first Rust project made from the templates, which makes it the trigger copier-python's design names for splitting a base layer out: a second layer needs the language-agnostic parts. Walk LID from the HLD: add copier-agentic-base (the language-agnostic baseline: hooks, mise base, CI stubs, the skills pin and its install, the session hook, the LID version gate, the links to the always-loaded rules that skills ship (delivery-loop's core and prior-art-search's trigger rule), the task-tracker wiring, and the knowledge-base site's book and checks) and copier-rust (Rust's linters, formatter, test runner, tool pins and CI stub) to the Components table and Key Design Decisions, with how a consumer applies two answers files. The language layers keep plain names (copier-python, copier-rust): once the base holds the agentic pieces they carry mostly language tooling, and renaming copier-python would cost every consumer an answers-file change. Move the knowledge-base design's template wiring from copier-python to copier-agentic-base (docs/intent/knowledge-base/knowledge-base-design.md, Where the pieces live, and the site design), and retarget the undelivered outbox drafts backlog/outbox/copier-python/wire-the-docs-site-pieces-into-the-template-mise-build-tasks.md and add-mermaid-rendering-and-a-ci-render-check-for-lld-diagrams.md where their work is language-agnostic. Check the reusable CI workflow's design (check-workflow) for what a second language layer's stub needs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The HLD's Components table and Key Design Decisions name copier-agentic-base and copier-rust, what each owns, and how a consumer applies both
- [ ] #2 The knowledge-base designs and the docs-site outbox drafts name copier-agentic-base as the template that wires the site
- [ ] #3 mise run check passes
<!-- AC:END -->
