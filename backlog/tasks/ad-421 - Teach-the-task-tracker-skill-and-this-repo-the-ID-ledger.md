---
id: AD-421
title: Teach the task-tracker skill and this repo the ID ledger
status: To Do
assignee: []
created_date: '2026-12-05T05:29:23Z'
updated_date: '2026-12-11T13:01:15Z'
labels: []
milestone: m-1
dependencies:
  - AD-420
  - AD-486
references:
  - docs/intent/task-tracker/task-tracker-design.md
priority: medium
type: feature
ordinal: 83000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f08d104a-880d-4bae-a43f-629c98f2b352
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once the ledger script exists (AD-420), agents in a repo that opts in must reserve each new task's ID, renumber by the ledger's rules, and may make the one ledger push; this repo needs the ids mise task, a CI job running the guard, and a line in AGENTS.md's Checkpoints rule saying the ledger push of `ids reserve` doesn't stop a session as other pushes do. Design: docs/intent/task-tracker/task-tracker-design.md (Task IDs; The skill). Specs: TASK-SKILL-026, TASK-SKILL-045, TASK-SKILL-046 to TASK-SKILL-051, TASK-REPO-016 to TASK-REPO-018. Two follow-ups from the design review belong here too: say in the LLD's *Opting in* that tasks still on unmerged branches when a repo opts in are reported by the guard until reserved, and `reserve` keeps a task's number unless it is below `start` or a reservation or another task already holds it, and otherwise renumbers it; and carry the `ids reserve` push exemption (TASK-REPO-018) into the copier-python outbox draft that brings the three-checkpoint cadence to rendered repos (backlog/outbox/copier-python/carry-the-three-checkpoint-session-cadence-to-rendered-repos.md). The push exemption also belongs in docs/decisions/checkpoint-cadence.md, whose "stop at once" sentence the Checkpoints rule applies, and the AGENTS.md line says that the ledger commits `ids reserve` builds, like its push, fall outside the commit and push rules. In the renumbering steps, a failed `ids check` (or a failed fetch before it) also makes the renumbering wait, with the agent telling the developer: widen TASK-SKILL-046's waits clause and the LLD's *Renumbering a task* bullet to say so. List `id_ledger` among the focus file's keys in references/task-format.md too, the part of TASK-SKILL-004 this design adds (the rest of that spec stays with AD-364). Add the eval case for TASK-SKILL-047's rule, and in the same change mark that spec *(eval)* and update tests/test_task_tracker_skill.py's list of eval specs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 the skill's eval case for running ids reserve after backlog task create passes
- [ ] #2 a test shows the CI guard job failing on a fixture repo that opts in and adds an unreserved task ID
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-486 (delivery-loop first slice) moved AGENTS.md's Checkpoints and Commits rules into the delivery-loop skill's core and deleted TASK-REPO-018, since a repo line contradicting a shared rule may lose (Claude Code defines no precedence between instruction files). When this task ships the ledger, add the exemption to the core instead: a clause in the skill's rules/commits.md that the ID reservation's commit to the ledger's own ref is outside the commit rule, and one in rules/cadence.md that its push to that ref doesn't stop the session, with specs in the delivery-loop leaf (docs/intent/delivery-process/delivery-loop/). Superseded in this task's description: the line in AGENTS.md's Checkpoints rule, TASK-REPO-018 in its spec range, and carrying the exemption into the three-checkpoint copier-python draft.
<!-- SECTION:NOTES:END -->
