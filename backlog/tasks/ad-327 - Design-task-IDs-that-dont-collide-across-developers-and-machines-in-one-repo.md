---
id: AD-327
title: Design task IDs that don't collide across developers and machines in one repo
status: In Progress
assignee: []
created_date: '2026-11-18T13:15:00Z'
updated_date: '2026-12-04T14:06:49Z'
labels: []
milestone: m-1
dependencies: []
references:
  - docs/intent/task-tracker/task-tracker-design.md
priority: high
type: spike
ordinal: 14000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f08d104a-880d-4bae-a43f-629c98f2b352
    role: worked
    date: '2026-12-04'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Backlog.md assigns sequential IDs. Its lock and worktree scan prevent collisions within one checkout and between worktrees on one machine, but two developers who each create a task before either pushes get the same ID, and the file names differ, so git merges both without a conflict. The task tracker's lint reports the duplicate after the merge, and the skill's renumbering step fixes it by hand. That is enough for one developer, not for a team, and a team needs this solved. Before searching, ask the developer whether creating a task must work offline and without push access: the answer decides whether a reservation on the forge can be the main scheme. Candidates to seed the search with: a reservation on the forge, either a ref per ID pushed with `--force-with-lease=<ref>:` so the push fails when the ref exists, or one counter ref advanced by fast-forward-only pushes (a cleanup that deletes per-ID refs races with clones whose main is stale); and the hash IDs some agent task trackers adopted for parallel agents. Run the prior-art-search skill on how file-based and git-backed trackers keep IDs unique across clones (collision-free IDs at creation, such as random or hash tokens or a per-developer prefix; IDs assigned at merge; a central allocator; detection and renumbering), including what each costs in readability and in compatibility with Backlog.md's CLI and views. Then propose a replacement for the assignment step alone: the task tool assumes only the shape <prefix>-<letters and digits>. Done when a docs/prior-art/ note classifies the candidates with licenses read from files, and the task-tracker LLD's open question 6 carries the chosen design or a recorded decision to keep sequential IDs.
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code:f08d104a-880d-4bae-a43f-629c98f2b352
created: 2026-12-04T13:41:36Z

---

Deferred from the prior-art note review (docs/prior-art/2026-12-04-task-ids-across-clones.md, wave 5): when designing the assignment step, decide whether to align the ledger ref layout and record format with Backlog.md planned shared-ref ID reservation (upstream task BACK-760 and BACK-760.1; issues #937 and #1063), so a later move to upstream costs little, and whether to offer the work upstream. BACK-760.1 covers one machine first, with remote sharing a later opt-in step, so waiting for it does not answer the cross-clone case.

---

author: claude-code:f08d104a-880d-4bae-a43f-629c98f2b352
created: 2026-12-04T13:58:50Z

---

Deferred from the prior-art note review (wave 6, a fork settled by the recommended reading): the note leans to a single counter ref but names a ref per ID (shuyi-engine) as the alternative, and karr shows a third layout, a counter ref (refs/karr/meta/next-id) pushed atomically with a create-only ref per task; the layout is for the design to choose. Weigh: contention (in every layout concurrent creators race for the same next number, since shuyi-engine takes the highest taken number plus one and karr takes the larger of its counter and the highest plus one; per-ID refs spread the load only if clients pick numbers apart, as with a block per clone), ref growth and fetch cost as per-ID refs pile up, the cleanup race with clones whose view is stale (named in this task), forge limits on ref counts, and how each layout binds a record to its task for the guard (shuyi-engine: owner per ref; edpa: created_at trailer). edpa was chosen for its implementation (Python, re-reads after an ambiguous push), not for its layout.

---
<!-- COMMENTS:END -->
