---
id: AD-484
title: Test what Claude Code does with a dangling rule link in a local session
status: To Do
assignee: []
created_date: '2026-12-10T13:11:21Z'
labels: []
milestone: m-6
dependencies: []
priority: high
type: spike
ordinal: 105000
references:
  - docs/decisions/process-component.md#open-questions
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 55762320-b9ff-4b7d-9688-1e4c795eda1a
    role: created
    date: '2026-12-10'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/process-component.md (Question 3, Open question 2) loads the `delivery-loop` skill's always-loaded core through a directory link under `.claude/rules/` whose target APM installs, so in every clone before `setup` the link dangles. The docs do not say what Claude Code does then. Test it in a local interactive session, launched under a terminal emulator such as tmux or a pty with the screen captured (as the interactive scenarios do), since a headless `claude -p` run can't show a launch warning or prompt and would record a false "silent": does a dangling rule link at launch get skipped silently, warn, fail or prompt? Also check whether the rules loaded once the target exists (for example with `/memory`). Record the result, with the Claude Code version, in the decision doc's Open question 2 and in the `delivery-loop` leaf's design once it exists. If it warns, fails or prompts, Question 3 goes back to the developer before the first slice builds on the link, with the committed-and-synced route as the likely answer.

**Why it matters:** the `delivery-loop` first slice builds on this link, and this result is one of the two that could reverse the delivery route.

**Why an agent:** a short scripted test in a scratch repo
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The behaviour of a dangling directory link under .claude/rules/ at launch, observed in an interactive session, is recorded with the Claude Code version it was seen on
- [ ] #2 A result that warns, fails or prompts is brought to the developer as a reversal of Question 3
<!-- AC:END -->
