---
id: AD-22
title: Tag a release so consumers get the skills and hooks
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-30T18:15:00Z'
labels:
  - surfaced
milestone: m-2
dependencies: []
references:
  - README.md#Status
  - docs/high-level-design.md#Versioning
  - git tag v0.3.1
  - copier-python:template/.config/copier-python/apm.yml:10
  - copier-python:template/.config/copier-python/apm.lock.yaml:8
  - apm.yml:7
  - docs/high-level-design.md#System Design (Versioning)
priority: high
type: chore
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: a1359d3a-1543-481a-84a6-bac89eb4e6cc
    role: worked
    date: '2026-11-16'
  - agent: claude-code
    id: adcd9127-7ed6-4e96-997f-ec40e55f351c
    role: created
    date: '2026-10-30'
  - agent: claude-code
    id: 74fedf90-fc50-4ed3-b207-4e56020ec31c
    role: finished
    date: '2026-12-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The template has delivered skills from a lock file since copier-python v0.3.0, but it pins this repo at v0.3.1. The last tag here is v0.3.1, and about 157 commits have landed since, including the session-wrap-up skill, the subagent notes hooks and the harvester. Tag a new release of this repo (major/minor per the HLD's Versioning rules), so template repos can bump their pin. Done when the tag exists and the README's Status no longer says those changes are unreleased.

**Why it matters:** Unblocks the template delivering every skill built since v0.3.1.

**Why the developer:** publishing a release is an outward-facing action
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Released as v0.4.0, tagged on the commit that sets this status. The README Status section no longer calls the work since v0.3.1 unreleased. The version is a minor one under the HLD Versioning rules: the check workflow asks nothing new of a repo, new skills and first rule files are not major, the LID bump (1.4.0 to 1.4.7) is a patch, and the preset change (LID patch updates automerge) needs no reaction from a consumer. Verified before tagging: the package installs with all four skills and both rules folders under APM 0.35.1, which copier-python pins, and under 0.36.1, which refused v0.3.1 (AD-580, fixed in the same commit).
<!-- SECTION:FINAL_SUMMARY:END -->
