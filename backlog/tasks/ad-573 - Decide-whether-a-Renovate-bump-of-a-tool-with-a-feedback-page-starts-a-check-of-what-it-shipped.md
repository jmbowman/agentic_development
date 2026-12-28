---
id: AD-573
title: >-
  Decide whether a Renovate bump of a tool with a feedback page starts a check
  of what it shipped
status: To Do
assignee: []
created_date: '2026-12-27T23:45:37Z'
labels:
  - inference
milestone: m-6
dependencies: []
references:
  - docs/tool-feedback/README.md
  - AD-203
  - AD-556
priority: medium
type: decision
ordinal: 154000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: created
    date: '2026-12-27'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
An inference from one session, for the developer to rule on. Renovate keeps the tools here current, but nothing prompts anyone to use what a new version brings. lidc 0.4.0 and 0.5.0 shipped fixes and features this repo had asked for, and on 2026-12-25 the repo still ran three of its fourteen checks, grepped for specs that lidc could list, and kept workarounds for bugs already fixed. The tools whose changes matter most here are those with a page in docs/tool-feedback/. Options: a rule that merging a minor or major bump of such a tool gets a task to read its release notes, update the page and list what to adopt or drop; a scheduled look at all the pages together; or no rule, relying on people to notice.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The ruling is recorded in the Tool feedback rule in AGENTS.md, or in the final summary here if there is to be no rule
<!-- AC:END -->
