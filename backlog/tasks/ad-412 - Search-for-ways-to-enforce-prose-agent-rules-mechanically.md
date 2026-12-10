---
id: AD-412
title: Search for ways to enforce prose agent rules mechanically
status: To Do
assignee: []
created_date: '2026-12-04T12:36:38Z'
updated_date: '2026-12-10T03:50:06Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/decisions/test-first.md
  - docs/process-lessons.md
  - AD-400
  - AD-215
  - docs/wiki/success-stories/README.md
  - docs/prior-art/2026-12-09-agentic-success-stories.md
priority: medium
type: search
ordinal: 82000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2fa720f4-077d-48bd-951c-cea33604fab4
    role: created
    date: '2026-12-04'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Many rules agents must follow live only as prose: in AGENTS.md working rules, docs/process-lessons.md, skill text, and developers' own instruction files (for example, edit files with the edit tool rather than shell heredocs, which agents still break now and then). The inventory covers the rules tracked in this repo; a rule found only in a developer's user-level instructions is restated generically, as the heredoc example is here, or recorded under backlog/private/, since this repo is public. Prose doctrine does not enforce itself (principle 1 of the process synthesis). The test-first decision (docs/decisions/test-first.md) ruled out Probity for test order only; the developer sees its fail-closed, model-judged checks on each write as a possible way to enforce other such rules. Inventory the rules that are prose today, sort them by what could check them (a deterministic hook on the tool call, a check of the result, a model judge like Probity's, or nothing), and run the prior-art-search skill on mechanisms for the last two kinds, Probity included, before anything is built. Separate from AD-400, which covers skill instructions and output rules, and from AD-215, which designs how hooks are built and delivered rather than which rules they enforce.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A note lists each prose rule with the kind of check that could enforce it, or why none can
- [ ] #2 A prior-art note classifies the candidate mechanisms, Probity among them, with licenses read from their license files
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 2fa720f4-077d-48bd-951c-cea33604fab4
created: 2026-12-05T00:39:16Z

---

The enforcement decision (docs/decisions/enforcement-model.md, AD-142) rules out a phase state machine and blocking in-session hooks that track phase state, but not a hook that blocks one tool call on a deterministic rule, nor a model-judged check of a specific prose rule. This search's candidates fit inside that; what it finds must not reintroduce phase gating.

---
<!-- COMMENTS:END -->
