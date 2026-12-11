---
id: AD-406
title: Rule on the first LLD probe findings for the task tracker
status: To Do
assignee: []
created_date: '2026-12-03T13:26:46Z'
updated_date: '2026-12-09T00:12:00Z'
labels: []
milestone: m-1
dependencies: []
references:
  - docs/intent/task-tracker/task-tracker-design.md
  - docs/intent/lld-probes/lld-probes-design.md
priority: medium
type: review
ordinal: 78000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 8cbde005-7c86-4e35-bfeb-6f6fc0fb2623
    role: created
    date: '2026-12-03'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-179 wrote two probes for leaf LLDs (`tools/lld-probes/`) and ran both on the task-tracker LLD on 2026-12-03 as their first use outside their own design. The session that ran them changed nothing in the task-tracker segment, so every finding is still to be ruled on. The edge-case probe traced 251 paths and reported 44 the LLD doesn't handle, 7 claims it could falsify and 3 passages with two readings. The decision-coverage check judged 34 of the 37 Decisions rows covered and 3 uncovered. The reader is told to report every unhandled path however small, so expect to reject many of the 44 in a line each; it marked seven as having little consequence itself. Whoever takes this may split it, for example the claims and uncovered rows first.

Both runs read the LLD as of commit 5641bff. AD-336 (In Progress) and AD-368 revise the same LLD, so check each item against the LLD as it stands before ruling: some may be stale.

The one-line items below are all that was kept. The readers' full reports (each finding's quoted passage, gap and consequence, and the spec IDs for the 34 covered rows) were not saved: these runs predate the readers writing their reports to disk (AD-407). To recover that detail, run the probe again as the `LLD probes` rule in `AGENTS.md` describes; the first runs cost about 117k tokens and 6 minutes (edge-case) and 113k tokens and 2 minutes (coverage). `tmp/review-waves/task-tracker/probes/` holds the same condensed lists and may be absent from your worktree.

The two runs have rows in `docs/review-log/2026-12-03-task-tracker.md` that count every finding as deferred here, unruled. When you have ruled, add one row for each run to that day's task-tracker file in `docs/review-log/`, with phase *Probe*, the run's *Wave* number (`1` for each), a *Lenses* cell that says the row gives the rulings on the 2026-12-03 run and so counts the same findings again, the counts of your rulings, and `–` for *Tokens* and *Time*, since the run's cost is on the 2026-12-03 row. Leave the 2026-12-03 rows as written.

Related tasks: AD-336 and AD-368 edit this LLD. AD-18 (the optional GitHub issue mirror) bears on uncovered row 11, since a spec that forbids copying tasks to issues would collide with it. AD-5.2 and AD-5.3 build lint, data, readiness, ranking and the GitHub lookup from this LLD, where most of the unhandled paths and falsified claims 2 to 4 sit.

The probe may not open `backlog/` or `tests/`, so it didn't check the LLD's claims about this repo's `backlog/config.yml` and `backlog/README.md`, the copier-python outbox draft, or what the named tests do.

**Falsified claims** (confidence as the reader gave it)

1. (high) Private work: "`check` gives the same answer with and without `--private`". A private draft with a finding of its own fails only `check --private`, and the task count differs.
2. (high) Layout, and the Archived dependencies row: the archive is "read only to look up an ID that no task in `tasks/` has". Lint's archived-task checks (unparsable frontmatter, an ID a task also uses) need every archived file read.
3. (medium) Context: "Anything the tool can't read … blocks rather than unblocks". A subtask whose frontmatter won't parse is left out of every view, so its parent reads as ready.
4. (medium) The GitHub lookup row: "One request bounds the wait to a single timeout". Over 100 uncached references make several requests, each with its own 15-second timeout.
5. (medium) Layout: moving the backlog "is then a config change". The rendered ignore rules name the literal `backlog/.cache/` and `backlog/.locks/`.
6. (high) Commands: the errors "every command but `help` stops for". Layout excepts `user` too.
7. (medium) Ranking: the example `hard deadline in 3d 10.3`. By the table it scores 7.4 at default weights.

**Decisions rows no spec reflects**

1. Row 11, *Blocker state, and tasks on GitHub*: nothing says tasks are not copied to GitHub issues. A push-only sync added beside the lookup would pass every spec (nearest: TASK-LOOK-001, TASK-GH-002, TASK-LOOK-018).
2. Row 24, *Backlog.md's `modified_files`*: no spec at all (nearest: TASK-FILE-002, TASK-FILE-004, TASK-SKILL-028).
3. Row 27, *Per-file key rules*: TASK-SKILL-032 limits imports, not the programs the tool starts, so a schema validator binary that `check` runs would pass.

**Unhandled paths** (section, then what happens when…)

1. Layout: `backlog.config.yml` at the root has no `backlog_directory` key, or a value that isn't a path.
2. Layout: the backlog directory isn't in a git repository, or `git` isn't installed.
3. Layout: an `origin` URL, a `target` or a reference has a path that isn't `<owner>/<repo>` (nested groups).
4. Layout: a file in `tasks/` or an outbox isn't a task file (not `.md`, no frontmatter, not a mapping), or a config or settings file parses but isn't a mapping.
5. Layout: two archived files in one folder share an ID, or an archived file's frontmatter ID differs from its name.
6. Lint: two loaded files share an ID, or a task has none. Which one do `why`, dependencies and the queues use?
7. Task files: `deadline_kind` is outside its values (little consequence).
8. Ranking: `effort` is absent or outside its values (little consequence).
9. Task files: `sessions` isn't a list, or a record is malformed or repeats a session and role.
10. Commands, `why`: a session record's `agent` isn't `claude-code`.
11. Task files: `dependencies`, `external_blockers` or `references` isn't a list, or holds an entry that isn't text.
12. Readiness: a dependency names no task, or a file left out for bad YAML, or a blocker is in none of the three forms.
13. Lint, Links: a forge-qualified blocker naming this repo points at an archived task that isn't `Done`.
14. Other repos: the clone records no default branch, or its local and remote-tracking branches differ. Which ref is read?
15. Other repos, per-machine settings: a `clone_roots`, `repos` or `private_root` path is relative, starts with `~` or doesn't exist.
16. Outbox drafts: two target repos share a repo name, two folders hold one `target`, or a folder's name differs from its target's.
17. Outbox drafts: with `--private`, a private draft's folder and slug match a public draft's.
18. Outbox drafts: a draft carries `parent_task_id`.
19. Reference forms: a blocker names a draft whose `status` is `Done`.
20. Commands, `next`: `--repo` names no outbox folder.
21. Ranking: drafts, which have no `id`, tie on score.
22. Milestones: two milestone files share an `id`, or one has none.
23. Commands, `milestone`: the ID names an archived milestone.
24. Commands, board: an open task has no `milestone`, or one that resolves to nothing.
25. Focus file: a pin is repeated, a key has the wrong container shape, or there is a fifth key (little consequence).
26. Delivering a draft: `focus.yml` pins the delivered draft, which leaves `check` failing while agents may not edit that file.
27. Delivering a draft: delivery stops after the receiving task exists, or is run twice.
28. Delivering a draft: no sending task waits on the draft, or the draft's own blockers name another outbox draft.
29. Private work: how an agent reads `private_root`, a value the tool ignored, and a refused write.
30. Private work: `--private` is run in a linked worktree, whose backlog directory has no `private/`.
31. GitHub lookup: the cache file is unreadable or not valid JSON, or `.cache/` can't be written.
32. GitHub lookup: one of several requests fails as a whole. Are the rest sent?
33. Lint: a finding isn't about one task file (the focus file, config, a milestone, a cycle, same-named drafts). What does its line look like? (little consequence)
34. Commands, `why`: the task is blocked or `Done`. What tier line? (little consequence)
35. Readiness: an ID has a subtask shape but no `parent_task_id`, or one naming a different task.
36. Context: the developer sets a priority through Backlog.md's CLI or board, or tells an agent to. Who writes `priority_set_by: human`?
37. The skill: the top task's `agent_tier` is above the running model's class, the queue is empty, or the developer names a human task.
38. The skill: a session stops, or the task becomes blocked, while it is `In Progress`.
39. The skill, finishing: a criterion can't be ticked, or a `Done` task proves unfinished.
40. Layout: who may archive a task, and an agent archiving an undone one.
41. The skill: `check` reports findings in tasks the agent didn't touch (little consequence).
42. The skill, milestones: no milestone's description covers a task, or several do (little consequence).
43. The skill, duplicate IDs: how the new ID is chosen.
44. Consumer wiring: the `tasks` task runs before the skill is installed.

**Passages with two readings**

1. Reading YAML: does another repo's unparsable file get this repo's consequences (a lint finding, exit 2), or only make the reference unreadable?
2. Outbox drafts: does the delivered task keep the `target` key?
3. Lint, Milestones: does the milestone rule (and `type` and `status` against the sender's config) apply to drafts, whose `milestone` is a proposal for the receiving repo?

**Why it matters:** seven statements in the LLD are probably false as written, and three recorded decisions can be reversed without failing a test.

**Why an agent:** rulings and LLD edits under LID; forks go to the developer through the decision log.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each finding and question below is ruled on: fixed in the LLD, written as an EARS line, recorded under Open Questions with a task, or rejected with a reason
- [ ] #2 The seven falsified claims are corrected in the LLD or shown to hold
- [ ] #3 The three uncovered Decisions rows each have a spec, a corrected row, or a recorded reason they need none
- [ ] #4 The rulings on each run are in the review log, as the description says
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-08: unhandled paths 2 and 3 are also AD-462's items, and paths 9, 11, 16, 18, 25, 27 to 29 and 43 overlap AD-464's list (a later edge-case probe on the same LLD). Rule each once, in whichever task is taken first, and cite that ruling from the other.
<!-- SECTION:NOTES:END -->
