---
title: Carry the three-checkpoint session cadence to rendered repos
status: To Do
assignee: []
created_date: '2026-12-02'
labels:
- loose-end
references:
- https://github.com/jmbowman/agentic_development/blob/main/docs/decisions/checkpoint-cadence.md
- https://github.com/jmbowman/agentic_development/blob/main/AGENTS.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
external_blockers:
- github.com/jmbowman/agentic_development#AD-372
- github.com/jmbowman/agentic_development#AD-403
sessions:
- agent: claude-code
  id: 06726228-3d74-4fa7-b088-b5dc2b60ff36
  role: created
  date: '2026-12-02'
target: github.com/jmbowman/copier-python
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
agentic_development trials a session cadence in which an agent stops for the developer three times per slice (intake questions, the intent artifacts together, the delivered tests and code) and, between those, takes the recommended answer to each question it would have asked and logs it for the next checkpoint. The rule lives in that repo's AGENTS.md ("Checkpoints"), with the reasoning in its docs/decisions/checkpoint-cadence.md. It depends on review loops standing in for the developer at each LID phase, so it travels with the review-wave rule. Give rendered repos the same cadence, in whatever form process guidance takes there. Done when a rendered repo's agents follow the cadence without per-repo hand edits.

**Why it matters:** Each rendered repo otherwise keeps a developer stop at every LID phase, which is where most of a slice's delivery time goes.

**Why an agent:** a template change once the delivery form is settled

**Blockers:** agentic_development's AD-372 settles how process guidance reaches template consumers, and its AD-403 judges the trial.
<!-- SECTION:DESCRIPTION:END -->
