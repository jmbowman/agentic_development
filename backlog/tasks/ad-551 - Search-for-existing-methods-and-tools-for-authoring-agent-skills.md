---
id: AD-551
title: Search for existing methods and tools for authoring agent skills
status: To Do
assignee: []
created_date: '2026-12-25T05:33:36Z'
labels: []
milestone: m-5
dependencies: []
references:
  - docs/prior-art/2026-12-23-following-loaded-instructions.md
  - docs/prior-art/2026-11-10-agentic-development-process-synthesis.md
  - AD-90
  - AD-549
priority: high
type: search
ordinal: 146000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 619befc2-5358-407d-90e6-101eef663a4d
    role: created
    date: '2026-12-25'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The repo has no method for writing a skill, and one is about to be drafted. Existing ones have been met in passing but never compared: superpowers writing-skills, which tests a skill against a no-guidance baseline (docs/prior-art/2026-11-10-agentic-development-process-synthesis.md), skill-creator from Anthropic and its skill authoring practices, and doctrine (docs/prior-art/2026-11-13-doctrine.md). Run the prior-art-search skill on methods, skills and tools that help an author choose a form for each requirement (script, checked record, named action, always-loaded rule, prose), keep a skill short, and find out early whether agents follow it. AD-400 covered which techniques work on loaded text, AD-90 covers output validators and AD-549 decision flows: cite them rather than search those again.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A prior-art note classifies the existing authoring methods and tools, with licenses read from their license files
- [ ] #2 The note says which parts the first version of the method in this repo should adopt or borrow, and what evidence each has
<!-- AC:END -->
