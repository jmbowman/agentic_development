---
id: AD-464
title: >-
  Rule on edge-case probe 6's findings on task-tracker LLD sections AD-336 left
  unchanged
status: To Do
assignee: []
created_date: '2026-12-08T23:55:01Z'
updated_date: '2026-12-09T01:00:06Z'
labels:
  - loose-end
milestone: m-1
dependencies: []
priority: medium
type: review
ordinal: 102000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: d6d9be4f-0b4a-455e-9680-287233bd92c5
    role: created
    date: '2026-12-08'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Edge-case probe 6 on the task-tracker LLD (2026-12-08), run on the sections AD-336's edge-audit edits touched, reported paths in text that slice didn't change, which the LLD doesn't say how to handle. The report was session-local, so each is restated here with the situation the LLD leaves open:
- Task files. F1: `dependencies`, `external_blockers` or `references` holding a list entry that isn't text (a number, a mapping). F2: a session record missing `agent`, `id`, `role` or `date`, with a `role` outside the three, a `date` that isn't a date, not a mapping, or one session listed twice with the same role. F3: a human task with `agent_tier`, or a task in `tasks/` with `target`. F4: a `references` path naming a file that doesn't exist. F5: how a `references` path (`docs/notes.md`) is told from an `<outbox folder>/<slug>` or forge-qualified reference when deciding which rule applies. F6: a draft with a `parent_task_id`. F7: a draft whose `milestone` or `type` is the receiving repo's and not this repo's. F8: two outbox folders whose drafts share a `target`, or a draft whose `target` is this repo.
- The focus file. F11: `weights` or `milestones` not a mapping, or `pins` neither a list nor a single ID. F12: `pins` naming one task twice, or holding an entry that isn't text. F13: an unknown top-level key (a typo such as `pin:`), which nothing reports. F14: a `milestones` key naming an archived milestone.
- The skill. F23: `private_root` set, but the write there fails (sandbox, read-only disk). F24: delivery stopping after the receiving task or issue exists but before the sending repo's references are replaced. F25: which task is "the sending task" when none, or several, wait on the draft. F26: renumbering a task another repo already names by forge path. F27: renumbering a duplicate subtask (`AD-12.1`), or one in an archive folder, in a ledger repo. F28: renumbering a task that has subtasks. F29: three or more files sharing one ID. F30: in a repo without a ledger, over what "the next free number" is found (worktree, other worktrees, branches). F31: what the agent writes in `priority_set_by` when the developer tells it the priority.
- Q4: whether, with `user` unset, an unassigned agent task taken from an un-narrowed queue needs the developer's confirmation (the Assignees bullet reads both ways).
AD-406 holds the first probe's unruled paths, several of which overlap these (its paths 9, 11, 16, 18, 25, 27 to 29 and 43): rule them together, or rule each in one task and cite it from the other. Why it matters: AD-5.2 and AD-5.3 build lint and the commands from these sections, and each gap is a place a builder must guess. Why an agent: an LLD and spec ruling slice.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each listed finding is fixed in the task-tracker LLD or specs, recorded as an Open Question with a task, or rejected with a reason recorded in the task's final summary
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Edge-case probe 7 (2026-12-09, after AD-336 review wave 1) added more paths in LLD text AD-336 didn't change. Commands. F5: where --root goes, and a global option given after the command. F6: next --repo naming no outbox folder, and a folder named all. F7: next -n negative or not an integer. F8: why for an ID two loaded files share. F9: milestone for an archived milestone. Q2: whether --type is an error for every value when config.yml lists no types. Delivering a draft. F12: which task is the sending task when none or several wait on the draft (as F25 above). F13: resuming a delivery interrupted after the receiving task or issue exists (as F24). F14: a deliverer, such as a session in the receiving repo, that can't write the sending repo. F15: the receiving task's ID changing (unreserved, or renumbered) after the sending repo cites it. F16: what the receiving task keeps of the draft's priority_set_by and sessions.

Edge-case probe 8 (2026-12-09, after AD-336 review wave 3), on the delivery bullets: F7: a draft's own <outbox folder>/<slug> blocker (it waits on another draft in the sending outbox) when the draft is delivered first, which names nothing in the receiving repo. F8: delivery when ids reserve reports the receiving task's ID unreserved, or the task is later renumbered (as edge-case 7 F15). F9: the sending task when none or several wait on the draft (as F25 and edge-case 7 F12).

Edge-case probe 9 (2026-12-09), on the per-machine settings: F7: XDG_CONFIG_HOME set to a relative path (the specs' header covers unset or empty only).
<!-- SECTION:NOTES:END -->
