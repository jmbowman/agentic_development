---
id: AD-551
title: Search for existing methods and tools for authoring agent skills
status: Done
assignee: []
created_date: '2026-12-25T05:33:36Z'
updated_date: '2026-12-29T23:46:27Z'
labels: []
milestone: m-5
dependencies: []
references:
  - docs/prior-art/2026-12-23-following-loaded-instructions.md
  - docs/prior-art/2026-11-10-agentic-development-process-synthesis.md
  - AD-90
  - AD-549
  - docs/prior-art/2026-12-25-skill-authoring-methods.md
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
  - agent: claude-code
    id: 45004644-dea7-446b-aef6-ab7f3231680d
    role: finished
    date: '2026-12-29'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The repo has no method for writing a skill, and one is about to be drafted. Existing ones have been met in passing but never compared: superpowers writing-skills, which tests a skill against a no-guidance baseline (docs/prior-art/2026-11-10-agentic-development-process-synthesis.md), skill-creator from Anthropic and its skill authoring practices, and doctrine (docs/prior-art/2026-11-13-doctrine.md). Run the prior-art-search skill on methods, skills and tools that help an author choose a form for each requirement (script, checked record, named action, always-loaded rule, prose), keep a skill short, and find out early whether agents follow it. AD-400 covered which techniques work on loaded text, AD-90 covers output validators and AD-549 decision flows: cite them rather than search those again.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A prior-art note classifies the existing authoring methods and tools, with licenses read from their license files
- [x] #2 The note says which parts the first version of the method in this repo should adopt or borrow, and what evidence each has
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The note docs/prior-art/2026-12-25-skill-authoring-methods.md classifies 32 methods and tools, with the license read from its file for each one that has a repository, and 54 papers. The verdict is a blend: the no-skill baseline and specification template of SkillForge, the failure-to-form table and wording test of superpowers, `claude plugin eval` for the runs, and a page of our own that no method found supplies, which chooses among a script, a checked record, a named action, an always-loaded rule and prose for each requirement. Its parts table gives AD-552 eight parts, each with its source and how good the evidence is.

Verified by reading: no candidate was installed or run. Six review waves compared the note with the sources; each of the first five found evidence that the note had misread or shortened too far, and the sixth found none. Risks: the search stopped on time, while rounds were still adding candidates; 27 of the papers were read by abstract only; three vendor guides have no license checked; and most of the evidence comes from other models.
<!-- SECTION:FINAL_SUMMARY:END -->
