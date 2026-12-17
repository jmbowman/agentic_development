---
id: AD-515
title: Create the copier-agentic-base and copier-rust repositories
status: To Do
assignee: []
created_date: '2026-12-17T04:05:26Z'
labels:
  - loose-end
milestone: m-2
dependencies:
  - AD-514
priority: medium
type: chore
ordinal: 123000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
    role: created
    date: '2026-12-16'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-514 designs two new template layers. Each needs a public repository created by the developer (agents don't create repositories): copier-agentic-base, which the copier-python base split fills (outbox draft copier-python/split-a-copier-base-layer-when-a-second-template-layer-is-ne), and copier-rust, whose first slice is the outbox draft copier-rust/build-the-rust-template-layer. Create both, empty or with a README, under the same owner as copier-python.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Both repositories exist and are reachable by the URLs the HLD's Components table gives
<!-- AC:END -->
