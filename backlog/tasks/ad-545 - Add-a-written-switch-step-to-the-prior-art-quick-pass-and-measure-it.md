---
id: AD-545
title: Add a written switch step to the prior-art quick pass and measure it
status: To Do
assignee: []
created_date: '2026-12-24T03:30:39Z'
updated_date: '2026-12-24T14:05:49Z'
labels: []
milestone: m-3
dependencies:
  - AD-548
references:
  - AD-400
  - AD-66
  - docs/prior-art/2026-12-23-following-loaded-instructions.md
  - AD-75
  - AD-549
priority: high
type: feature
ordinal: 142000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: ba139fd8-fb05-4344-8583-4bee78c1f268
    role: created
    date: '2026-12-23'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
None of nine quick passes in the 2026-12-23 eval runs switched to the full method, though SKILL.md states when to (Evals 21 to 23, docs/review-log/2026-12-23-prior-art-search.md). All nine final reports state the facts that should have triggered the switch, beside or below the verdict, and one also named the rule. Rows that appear only in the report would repeat what failed, so they are written before it. AD-400 found that adding reasons or emphasis is unlikely to help, and recommends a required written step instead: after classifying, the agent writes a row for each candidate and each hard criterion or requirement of the core need (met, not met or unread, with its source) and, for each one not met, whether the addition would be a small extension on a base built to be extended, naming the extension point; it then picks one of two named actions, "report" or "switch to the full method". The skill also says that switching is a correct way for a quick pass to end: agents often state that a check failed and carry on, and a named alternative that counts as success is what helped in the nearest experiments. The same wording can cause needless switching, so the case that should stay a quick pass is tested too. If the rows come out right and the action wrong, the next thing to try is a script that computes the action from the rows. Where the step sits is an open design question in the note. The change to the skill walks LID.

AD-75 holds an open question that bears on this: quick-pass-small-library wants adopt or build on, but its two likeliest libraries both meet the hard criteria, which should trigger the switch. A switch in that case is not a regression until that is settled.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Before it reports, a quick pass writes, for each candidate it will present, whether each hard criterion and each requirement of the core need is met, and for each one not met whether a small extension at a named extension point would supply it, and then states whether it reports or switches
- [ ] #2 Three runs each of quick-pass-gap, quick-pass-close-candidates and quick-pass-escalates are compared with a baseline on the same model (0 of 9 on Sonnet 5.5; nine runs of the unchanged skill once AD-548 has moved the evals to a newer one), and the switch counts are in the review log
- [ ] #3 At least three quick-pass-small-extension runs in which the skill fired are checked for switching when they should not
- [ ] #4 docs/wiki/what-agents-follow.md records the result
<!-- AC:END -->
