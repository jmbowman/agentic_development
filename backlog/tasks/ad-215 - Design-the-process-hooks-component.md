---
id: AD-215
title: Design the process component's gates-and-hooks leaf
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-10T13:12:44Z'
labels:
  - open-question
milestone: m-6
dependencies:
  - AD-140
  - AD-142
  - AD-372
  - AD-483
references:
  - docs/high-level-design.md:220
  - docs/decisions/process-component.md
  - README.md#What's in this repo
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/process-component.md (Question 1) places the process's hooks in the gates-and-hooks leaf under the `delivery-process` sub-HLD: the sandbox baseline for gate state, the hooks that record state into it, the advisory earned-stop hook, the commit and pull-request gates, the autonomy-rung policy and sealed commit messages, and how Claude Code hooks reach consumer repos, which covers the subagent notes hooks' delivery to APM-installed consumers (who today add settings by hand). Write that leaf's LLD through LID, with its design of hook delivery. The design holds the constraint the decision sets: the process degrades gracefully where an environment forbids a repo's own hooks. Every step and every check of the result still runs there, at hand-back and in CI, and what only a hook can supply (protected gate state, and sealed commit messages, so such a repo stays at commit rung 0) is stated as unavailable. Its options for hook delivery are what AD-152's ruling chooses between. Done when the leaf's LLD exists and the sub-HLD links it.

**Why it matters:** Gets hooks to consumers that install skills with APM, who currently get none.

**Why an agent:** agent drafts under LID; developer reviews at the stops
<!-- SECTION:DESCRIPTION:END -->
