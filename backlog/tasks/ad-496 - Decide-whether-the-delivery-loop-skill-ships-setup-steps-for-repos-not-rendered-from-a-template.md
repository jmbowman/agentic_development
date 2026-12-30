---
id: AD-496
title: >-
  Decide whether the delivery-loop skill ships setup steps for repos not
  rendered from a template
status: To Do
assignee: []
created_date: '2026-12-11T14:19:16Z'
updated_date: '2026-12-30T18:33:54Z'
labels: []
milestone: m-6
dependencies:
  - AD-486
priority: low
type: decision
ordinal: 113000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 0f05b27d-6b3b-4b0f-97eb-2f0e5b19d114
    role: created
    date: '2026-12-11'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The delivery-loop leaf (docs/intent/delivery-process/delivery-loop/delivery-loop-design.md, How the guidance reaches repos, Another repo) says a repo that installs the skill other than through a template gets the core by adding its own link from .claude/rules/ to the installed skill's rules/, the ignore lines for commit-message.md and tmp/review-waves/, and the pointer line in AGENTS.md. No spec has the shipped skill tell such a repo this, so its developer only learns it from this repo's design docs. Decide whether SKILL.md routes to a setup section that states those steps (and, if so, add its spec through the leaf), or whether rendered repos and this repo are the only supported routes and the LLD says so. Raised in AD-486's intent review loop (wave 4, A4).

**Why it matters:** a repo adopting the skill without the template gets the step references but not the always-loaded core.

**Why an agent:** a design ruling for the developer, then a small leaf change
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
From AD-486's delivery loop (wave 19, C19-5): .claude-plugin/plugin.json's description lists three skills and not delivery-loop. Add it, with whatever this task decides a plugin user must do to load the core (a plugin install gives the skill but not the .claude/rules/ link).

The same question now holds for prior-art-search, which ships a rule too (rules/trigger.md, AD-544): a repo that installs it other than through a template needs a link from .claude/rules/prior-art-search to the installed skill's rules/, and a plugin install doesn't load it. Without the rule the skill runs from its description alone, so the gap is smaller than for delivery-loop. Settle both in one ruling.

2026-12-30 (AD-580 delivery review): a plugin install does not bring the LID skill either. LID is a dependency only in `apm.yml`, so it comes with an APM install, and `.claude-plugin/plugin.json` declares no dependencies. The `delivery-loop` row of the README says the skill needs the LID skill, but not that the plugin leaves it out. Any set-up steps this task settles on should include installing LID, and so should the description of the plugin if it comes to name `delivery-loop`.
<!-- SECTION:NOTES:END -->
