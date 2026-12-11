---
id: AD-173
title: Write path-scoped rule files for code authoring as negative constraints
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-06T12:15:52Z'
labels:
  - prior-art
milestone: m-6
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#7. The
    implementation loop
  - docs/high-level-design.md:61
  - docs/prior-art/2026-12-06-shared-guidance-delivery.md
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Use Claude Code's native `.claude/rules/*.md` with `paths:` to load compact authoring rules for the files an agent touches. Write each rule as a 'don't', traced to a real failure (a large study found every helpful rule was a negative constraint). Done when rule files exist in this repo with a test or eval showing they load. Shipping them to rendered repos is AD-490.

**Why it matters:** Keeps authoring rules small and loaded only where relevant.

**Why an agent:** writing rule files from recorded failures
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-372's ruling (docs/decisions/process-component.md, Question 4) amended HLD tenet 9: committed instructions live in the project's AGENTS.md and in rule files that load by default, such as those a template ships at a pinned version, that AGENTS.md points to. A template-shipped rule set chooses its own packaging; the `delivery-loop` skill's route (rule files inside the owning skill, reached through a directory link under .claude/rules/) is one option. The template delivery is split out as AD-490, which waits on the `delivery-loop` first slice (AD-486); the in-repo rule files don't wait.
<!-- SECTION:NOTES:END -->
