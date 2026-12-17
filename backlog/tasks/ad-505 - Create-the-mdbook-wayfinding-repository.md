---
id: AD-505
title: Create the mdbook-wayfinding repository
status: To Do
assignee: []
created_date: '2026-12-15T05:02:00Z'
updated_date: '2026-12-15T05:30:00Z'
labels: []
milestone: m-8
dependencies:
  - AD-251
  - AD-515
  - AD-516
external_blockers:
  - copier-python/split-a-copier-base-layer-when-a-second-template-layer-is-ne
  - copier-rust/build-the-rust-template-layer
priority: medium
type: chore
ordinal: 116000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
    role: created
    date: '2026-12-14'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-251's wayfinding design (docs/intent/knowledge-base/wayfinding/wayfinding-design.md) puts mdbook-wayfinding in a repository of its own, licensed MIT OR Apache-2.0, released with its own tags and prebuilt binaries. Creating a repository reaches outside this repo, so the developer does it; AD-453 builds the preprocessor there and waits on this. The new repository also receives the wayfinding LLD and its KB-WAY specs, since a spec lives in the repo whose tests are its evidence (docs/intent/knowledge-base/knowledge-base-design.md, Where the pieces live); AD-453 moves them when its build starts. Create it from the template layers, copier-agentic-base and copier-rust, once both are released, so the build starts under the full baseline, with a skills pin that includes the delivery-loop skill (AD-516).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A repository named mdbook-wayfinding exists that AD-453's session can push to
- [ ] #2 It is rendered from released copier-agentic-base and copier-rust, and its check passes on the empty project
<!-- AC:END -->
