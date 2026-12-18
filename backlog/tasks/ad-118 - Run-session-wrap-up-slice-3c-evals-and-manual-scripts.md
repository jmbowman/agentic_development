---
id: AD-118
title: Run session-wrap-up slice 3c manual scripts
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
  - spec
milestone: m-4
dependencies:
  - AD-117
references:
  - docs/intent/session-wrap-up/session-wrap-up-specs.md#Fast checks (slice 3c)
  - evals/session-wrap-up/manual.md
priority: medium
type: eval
performer: human
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once slice 3c is built, run the manual scripts for its *(manual)* fast-check specs (WRAP-GATE-011, -012, -032, -033) in a live Claude Code session, then paste the output for triage. Done when each has a dated result and a review-log row exists.

**Why it matters:** Verifies that fast checks run after applying items, skip what changes git state and report failures without reverting.

**Why the developer:** paid eval runs and live interactive sessions are run by the developer
<!-- SECTION:DESCRIPTION:END -->
