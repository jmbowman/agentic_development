---
id: AD-516
title: Release agentic_development once the delivery-loop skill has landed
status: To Do
assignee: []
created_date: '2026-12-17T04:05:27Z'
labels:
  - loose-end
milestone: m-2
dependencies:
  - AD-486
priority: medium
type: chore
ordinal: 124000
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
The delivery-loop skill (AD-486) is the first skill in the package to change how consumers work, so its landing is worth a new tag: the templates pin the skills package by tag, and the new template layers (AD-514) and the projects made from them, mdbook-wayfinding first, should start from a version that includes it. Decide the version under the HLD's Versioning rules (a new requirement on consumers is a major version), then tag it; Renovate's apm manager then proposes the bump in each template repo.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A tag of this repo includes the delivery-loop skill, at the version the HLD's Versioning rules give
<!-- AC:END -->
