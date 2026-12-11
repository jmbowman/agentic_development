---
title: Make three checkpoints the default answer to the checkpoint_cadence question
status: To Do
assignee: []
created_date: '2026-12-02'
labels:
- loose-end
references:
- https://github.com/jmbowman/agentic_development/blob/main/docs/decisions/checkpoint-cadence.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/decisions/process-component.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
external_blockers:
- github.com/jmbowman/agentic_development#AD-403
- copier-python/load-the-delivery-loop-core-and-offer-the-checkpoint-cadence
sessions:
- agent: claude-code
  id: 06726228-3d74-4fa7-b088-b5dc2b60ff36
  role: created
  date: '2026-12-02'
target: github.com/jmbowman/copier-python
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
agentic_development trials a session cadence in which an agent stops for the developer three times per slice (intake questions, the intent artifacts together, the delivered tests and code) and, between those, takes the recommended answer to each question it would have asked and logs it for the next checkpoint (its docs/decisions/checkpoint-cadence.md). Its docs/decisions/process-component.md ships the cadences in the `delivery-loop` skill's core and has rendered repos choose one through a `checkpoint_cadence` copier question, added by the draft copier-python/load-the-delivery-loop-core-and-offer-the-checkpoint-cadence with a stop at every LID phase as its default. Once agentic_development's AD-403 keeps the three-checkpoint cadence, change the question's default for new repos to three checkpoints in a later release; existing answers stay as they are.

The release must also settle how a render or update that never shows the question is treated (copier's `--defaults`, or an update with `--skip-answered --defaults` in a repo that has no answer). LID lets its stops go only by the user's express authorization, so such an unseen answer doesn't count as the developer's choice of three checkpoints unless the release says why it meets LID's "expressly authorized". Done when new repos take three checkpoints by default and the unseen case is settled.

**Why it matters:** Each new rendered repo otherwise starts with a developer stop at every LID phase, which is where most of a slice's delivery time goes.

**Why an agent:** a template change once the trial is judged

**Blockers:** agentic_development's AD-403 judges the trial, and the question must exist first (copier-python/load-the-delivery-loop-core-and-offer-the-checkpoint-cadence).
<!-- SECTION:DESCRIPTION:END -->
