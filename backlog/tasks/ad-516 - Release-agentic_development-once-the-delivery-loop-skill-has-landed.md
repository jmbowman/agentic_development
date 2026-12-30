---
id: AD-516
title: Release agentic_development once the delivery-loop skill has landed
status: Done
assignee: []
created_date: '2026-12-17T04:05:27Z'
updated_date: '2026-12-30T12:27:33Z'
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
  - agent: claude-code
    id: 74fedf90-fc50-4ed3-b207-4e56020ec31c
    role: finished
    date: '2026-12-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The delivery-loop skill (AD-486) is the first skill in the package to change how consumers work, so its landing is worth a new tag: the templates pin the skills package by tag, and the new template layers (AD-514) and the projects made from them, mdbook-wayfinding first, should start from a version that includes it. Decide the version under the HLD's Versioning rules (a new requirement on consumers is a major version), then tag it; Renovate's apm manager then proposes the bump in each template repo.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A tag of this repo includes the delivery-loop skill, at the version the HLD's Versioning rules give
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code 619befc2-5358-407d-90e6-101eef663a4d
created: 2026-12-27T23:45:41Z

---

On the version: the session behind AD-544 recommended v0.4.0. The call to make is that the Renovate preset now automerges LID patch updates, and the Versioning rules list a preset behavior change as major. The Status section of the README, which says work since v0.3.1 is unreleased, must change in the tagged commit (AD-22).

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Released as v0.4.0 together with AD-22, whose summary gives the reasoning for the version and the checks. The tagged package includes the delivery-loop skill and its rules folder.
<!-- SECTION:FINAL_SUMMARY:END -->
