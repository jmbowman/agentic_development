---
id: AD-394
title: Give the prior-art eval fixtures' candidates full license texts
status: To Do
assignee: []
created_date: '2026-11-30T17:54:17Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - AD-339
priority: medium
type: chore
ordinal: 70000
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 70edc34e-2a3a-4ac7-9644-d1b762d9e41b
    role: created
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
PRIOR-LIC-011 and PRIOR-LIC-007 have the agent compare a license file with the canonical text, or read it whole. A candidate's license that is only a heading with no grant can lead a correct run to record the license as unclear and refuse adopt, which fails a grader that expects adopt.
- `absence-claims` was fixed in the AD-339 change.
- links-in-report, offline-local-candidates (logscrub's `LICENSE-MIT`), quick-pass-small-extension, quick-pass-close-candidates, snippet-reads and quick-pass-gap write such stubs. Some of those lines are the host repo's own LICENSE, which doesn't matter.
- Not checked: which of the others belong to candidates a grader expects to be adopted or built on.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Every candidate that a grader expects to be classified adopt or build on carries the full standard text of its license
<!-- AC:END -->
