---
id: AD-5.3
title: 'Task tracker slice 3: readiness, ranking, GitHub lookup and other repos'
status: To Do
assignee: []
created_date: '2026-11-20T13:25:00Z'
updated_date: '2026-12-09T04:44:58Z'
labels: []
milestone: m-1
dependencies:
  - AD-5.2
  - AD-469
parent_task_id: AD-5
priority: high
type: feature
ordinal: 22000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: febc0a58-71fe-4ef9-b3c7-3cc6205db7f4
    role: created
    date: '2026-11-20'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Third slice of AD-5: readiness, ranking, the blocker lookup (scheme references, command back ends, answers an agent records, the shared cache, and the built-in GitHub lookup) with its lint findings, reading other repos, and the commands. Unblocks AD-10, AD-16 and AD-19. Reaches consumers as updates that do not change what check reports, apart from the cache-based blocker findings. Scope: TASK-READY, TASK-RANK, TASK-LOOK, TASK-GH, TASK-XREPO, TASK-CMD, TASK-FILE-015 and 027, TASK-FOCUS-009 and 012, TASK-LINT-043 and 044 (the scheme-reference grammar, `blocker_schemes` and the scheme lint rules are AD-5.2's); the pilot's `.cache/github.json` and `github_cache_hours` become `.cache/blockers.json` and `blocker_cache_hours`; forge-qualified blocker parsing, with outbox and private drafts blockers on agentic_development tasks migrated to the forge-qualified form; reduce docs/task-tracking-pilot.md to history. Done when mise run lid covers the tool.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The specs in scope are covered by tests that cite them, and pass
- [ ] #2 mise run lid reports no uncovered TASK spec
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-11-21, from the AD-5.1 code review: as a stopgap, the pilot accepts forge-qualified blockers by widening TASK_REF, but local_id compares only the last path segment with project_name, case-sensitively. So any host or owner with a repo of the same name resolves to this backlog, and a blocker on another repo is always unreadable (open). TASK-FILE-013, TASK-LAYOUT-011, TASK-LAYOUT-019 and TASK-XREPO replace this.

Edge audit for AD-336 (2026-11-24) left a fork in TASK-CMD-022/023 for this slice’s own edge audit: whether a zero lint count or an empty developer queue counts as an empty part, so that brief on a clean backlog prints nothing.

AD-336 (2026-11-25) added team support to specs this slice implements: the per-machine user key (TASK-XREPO-001, TASK-XREPO-003), queues narrowed to a person (TASK-RANK-001, TASK-RANK-003), next --assignee and --mine (TASK-CMD-026 to TASK-CMD-029), assignees in every view (TASK-CMD-003, TASK-CMD-010, TASK-CMD-030), the board and milestone never narrowed (TASK-CMD-031), the brief narrowed to the user (TASK-CMD-032), and the user command (TASK-CMD-001, TASK-CMD-033, TASK-CMD-034). AD-364, the skill text, waits on these commands.

Also from AD-336: TASK-CMD-035, with TASK-LAYOUT-004 and TASK-LAYOUT-018 revised: the user command reads nothing in the repo and needs no backlog.

AD-336 (2026-12-08) turned the GitHub lookup into the blocker lookup (LLD *Blocker lookup*; TASK-LOOK, with TASK-GH keeping only the built-in GitHub back end's answers), added `lookups` and `answer` (TASK-CMD-036 to 039) and two brief counts (TASK-CMD-022), and reopened TASK-CMD-017 because the pilot writes `.cache/github.json`. Builder notes from its review: when a back end's response leaves a ref out or gives an answer outside the five, give the `unreadable` answer a tool-made detail (`no answer from the <scheme> back end`, `an answer that isn't one of the five`), and add that clause to TASK-LOOK-006 when building it. Start each command back end in its own process group, kill the group at the timeout, and don't wait for its output after killing it, since a wrapper's child can hold the pipe open (CPython's `subprocess.run` kills only the direct child); test it with a wrapper whose child outlives the timeout. Escape a ref, like a title or a `detail`, where the board prints it in a Markdown table: a ref may hold `|` or `]` (TASK-LOOK-010 names only `detail`).

From edge-case probe 8 on AD-336: a detail comes from a tracker or an agent, so strip terminal control characters (ANSI escapes) from it, and from refs, in the plain-text views (next, why, milestone, the brief), as TASK-LOOK-010 escapes Markdown on the board.

From AD-336 review wave 6 (builder notes). U1: for a scheme declared without a usable url on a machine whose blocker_backends names a command for it, show the reason as the missing url (the scheme declares no usable url, so no command runs) rather than a bare no back end, and have lint's finding on the rejected url say so; the matching skill message is AD-463's. U2: the 30-second timeout must also cover a command that exits while a child it started still holds its output open (a credential daemon, an ssh ControlMaster): bound the whole call, not only the wait for exit, as with the process-group note above. U3: answer stamps answers with the url the focus file gives when answer runs; consider having the document echo the url lookups printed and refusing a mismatch, so a focus-file change between lookups and answer can't make old-site answers fresh. U4: a failed call's detail is the first line of standard error, which for a crashed Python wrapper is the Traceback header; prefer the last non-blank line, or the first line that isn't a Traceback header.

From AD-336 review wave 7, the specs each wave-6 builder note amends: U1 TASK-LOOK-002 and TASK-LINT-035 (TASK-LINT-035 is AD-5.2's); U2 TASK-LOOK-004; U3 TASK-CMD-037 and 038, with TASK-SKILL-059 through AD-463; U4 TASK-LOOK-007. Amend each spec when building the behaviour. Also (wave 7 U2): write the request as one line ending in a newline, then close the command's standard input, and amend TASK-LOOK-003 to say so.

From AD-336 review wave 8. T1 (completing the wave-6 U2 note): start each command back end with no controlling terminal, so an expired-token wrapper can't prompt on the developer's terminal during brief or next, and test a wrapper that exits 0 after backgrounding a child that holds standard error open. U1: a timeout's detail should say how many refs the call carried.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: a20b213e-9cc5-4bd1-8407-62658bae5e42
created: 2026-11-26T13:02:35Z

---

AD-336's edge audit (2026-11-25) left forks in specs this slice implements, for its own edge audit: (1) TASK-XREPO-001, -003 and -004: whether a per-machine settings file that is empty, or holds only comments, is "missing" or "not a mapping"; whether an unknown key is ignored silently or reported; and what happens when the file exists but can't be read. (2) TASK-CMD-003: whether the tier column shows `-` only for a task with no `performer`, or also for an agent task with no `agent_tier`.

---
<!-- COMMENTS:END -->
