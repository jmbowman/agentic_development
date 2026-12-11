---
id: AD-463
title: Teach the task-tracker skill blockers in other trackers
status: To Do
assignee: []
created_date: '2026-12-08T23:42:58Z'
updated_date: '2026-12-11T05:28:49Z'
labels: []
milestone: m-1
dependencies:
  - AD-5.3
priority: medium
type: feature
ordinal: 101000
performer: agent
agent_tier: moderate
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
The task-tracker design now names blockers in trackers other than GitHub as <scheme>:<ref> references in schemes the focus file declares, answered by a back end each machine names in its per-machine settings, or by an agent that reads the tracker through its own tools (an MCP server) and records what it read with the task tool's answer command (AD-336; LLD sections Task files, Blocker lookup and The skill). The skill text and its format reference describe only the gh:, forge-qualified and outbox forms, and say nothing about lookups, answer or scheme references in drafts at delivery. Specs in scope: TASK-SKILL-052 to TASK-SKILL-061, with eval cases for TASK-SKILL-053 and TASK-SKILL-054 (an agent answers references marked as having no back end from a tracker it can read, and never answers done for an item closed without its work done). Those two are worded as skill-text rules because a test requires an eval case for every spec marked (eval); when this task adds the cases, reword them as agent-behaviour specs with that marker and update test_specs_mark_the_four_eval_rules, as AD-364 does for TASK-SKILL-035 and 044. TASK-SKILL-059 puts the back-end protocol and the answer document in references/task-format.md, so developers writing a back end and agents recording answers have them in the installed skill. The skill should also show how to pass answer its document under its own shell rules (no heredocs or $'...'), covering an apostrophe in a detail such as a Won't Do status. Text that AD-5.3 makes false, to correct here: SKILL.md and backlog/README.md say --offline skips only GitHub lookups, task-format.md calls .cache/ the GitHub lookup cache, and the command tables lack lookups and answer; backlog/README.md is in this task's scope for that reason. TASK-SKILL-004's scheme part and TASK-SKILL-034's widened delivery are AD-364's, which already holds those specs; the format reference's focus-file paragraph must use blocker_schemes and blocker_cache_hours. Why an agent: skill text and eval cases from written specs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The skill text satisfies TASK-SKILL-052 and TASK-SKILL-055 to TASK-SKILL-061, checked by structure tests
- [ ] #2 Eval cases for TASK-SKILL-053 and TASK-SKILL-054 pass
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
From AD-336 review wave 3: the skill and task-format.md can say that deleting backlog/.cache/blockers.json is safe and makes the next run look every blocker up again, for a developer who has acted on an undone or not-found finding and wants a fresh answer before the cached one expires.

From AD-336 review wave 4. D2 (a fork, reading (b) recommended): the LLD's delivery bullet keeps a gh: reference as it is on either route, but also writes every scheme reference in an issue as a URL or text; settle it so that in an issue a gh: reference is written as a URL or owner/repo#n like the rest, and make TASK-SKILL-057 and the LLD say the same. U2: at each session start, TASK-SKILL-053 has the agent read every no-back-end blocker of every open task, in every worktree; weigh, with AD-465, narrowing those reads to the blockers of the developer's queue or the task about to be taken (perhaps a lookups filter).

From AD-336 review wave 5 (T1): nothing installed tells a developer how to name a back end on their machine. Widen TASK-SKILL-059 (and the LLD's task-format.md bullet) to give the per-machine settings file's path, the blocker_backends key and its shape (program absolute, ~/ or a bare name on PATH; a relative path is refused), that a gh entry replaces the built-in lookup, and that one bad entry drops the whole key; consider a README pointer.

From AD-336 review wave 6 (U1): when lookups marks a scheme backend false because the repo declares it without a usable url while this machine names a command for it, the skill's message to the developer should say the url is missing, not that the machine has no back end.

From AD-336 review wave 7. T1: step 6 of the installed SKILL.md says to fix any problem check reports about the task; give it the exception TASK-SKILL-052, 057 and 060 make for the findings TASK-LINT-043, 044 and 055 (never drop or re-point the blocker, tell the developer), with a structure test that checks it; TASK-SKILL-009 stays as it is. U2: the format reference says the request is the whole of standard input, so a back end reads it to the end.

From AD-336 review wave 8. T4: if AD-364 hasn't yet written the blocker_schemes part of TASK-SKILL-004, give the key's values here too (null, or a mapping whose url contains {ref}; gh is not a key), since TASK-SKILL-052 has agents propose entries. U1: the format reference (TASK-SKILL-059) should say the 30-second timeout covers the whole call, which carries every stale ref of the scheme, so a back end should look them up in one batch query or in parallel; one at a time stops fitting as the backlog grows, and a timed-out call stores no answers.

From the AD-469 slice's review (wave 3, C2): if this task writes the blocker_schemes values ahead of AD-364 (wave 8 T4 note above), also add the sentence that a third-party project's tracker gets a scheme named after the project.
<!-- SECTION:NOTES:END -->
