---
id: AD-484
title: Test what Claude Code does with a dangling rule link in a local session
status: Done
assignee: []
created_date: '2026-12-10T13:11:21Z'
updated_date: '2026-12-11T04:12:04Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/decisions/process-component.md#open-questions
priority: high
type: spike
ordinal: 105000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 55762320-b9ff-4b7d-9688-1e4c795eda1a
    role: created
    date: '2026-12-10'
  - agent: claude-code
    id: 90290d8e-7ecc-48d8-aec1-e8c2cd276ba1
    role: worked
    date: '2026-12-10'
  - agent: claude-code
    id: 90290d8e-7ecc-48d8-aec1-e8c2cd276ba1
    role: finished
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
- [x] #1 The behaviour of a dangling directory link under .claude/rules/ at launch, observed in an interactive session, is recorded with the Claude Code version it was seen on
- [x] #2 A result that warns, fails or prompts is brought to the developer as a reversal of Question 3
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Ran the test in tmp/ad-484/ (setup.sh builds the scratch repo; drive.py drives claude under a pty with pyte; screens and debug logs in tmp/ad-484/out/). First runs, with the scratch repo in the session scratchpad, were void: the debug log said it was not loading that repo's CLAUDE.md or .claude/rules because the path was laid out like a session scratchpad (that log wasn't kept). Result on 2.1.345: dangling link skipped silently; target loads once created. Recorded in the decision doc; AD-486 commented to carry it into the leaf.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Tested a dangling directory link under .claude/rules/ in local interactive Claude Code 2.1.345 sessions (pty-driven, screens captured, debug logs, /memory and a codeword probe). Result: skipped silently, with no warning, error or prompt, and the other rules still load; once the target exists, gitignored or not, its rules load with no approval dialog, listed by target path. Recorded in docs/decisions/process-component.md (Question 3, Selection, Open question 2 local half, Evidence); AD-486 commented so the delivery-loop leaf records it. No reversal of Question 3, so criterion 2 needs no escalation. Risk: a later Claude Code version could behave differently; the decision doc says that reopens Question 3. Scripts and evidence in gitignored tmp/ad-484/. Review loop: 3 waves.
<!-- SECTION:FINAL_SUMMARY:END -->
