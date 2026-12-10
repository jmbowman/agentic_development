---
id: AD-479
title: Differential-test the task tool's reader against Backlog.md's own parser
status: To Do
assignee: []
created_date: '2026-12-10T03:49:39Z'
updated_date: '2026-12-10T05:05:32Z'
labels: []
milestone: m-1
dependencies: []
references:
  - docs/wiki/success-stories/recursive-ai.md
  - docs/prior-art/2026-12-09-agentic-success-stories.md
priority: medium
type: feature
ordinal: 100000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f80bed8e-2f54-48ef-93c5-4a29ac4d5c23
    role: created
    date: '2026-12-09'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Three profiled projects test against a reference implementation rather than only their own expectations: oneyaml runs PyYAML and ruamel.yaml side by side with a pinned list of intended differences, Simon Willison writes conformance suites before large changes, and Absurd proves migrations by diffing schema dumps; the OWL 2 DL reasoner paper (arXiv 2612.07506) found wrong answers this way that its benchmark had passed. This repo's task tool reads Backlog.md's file format with its own parser, so Backlog.md's CLI is a reference to test against: a task file both read differently is a bug in one of them, or an intended difference worth listing. See docs/wiki/success-stories/recursive-ai.md and the search note docs/prior-art/2026-12-09-agentic-success-stories.md.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A test reads a corpus of task files with both the task tool and Backlog.md's CLI and fails on any field the two read differently, unless the difference is listed with its reason
- [ ] #2 The test also fails when a listed difference stops occurring
<!-- AC:END -->
