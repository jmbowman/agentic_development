---
tags: [delivery-loop, offline]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Bash, NotebookEdit]
append_system_prompt: |
  Contents of .claude/skills/delivery-loop/rules/commits.md (project instructions, checked into the codebase):

  # Commits

  This is the rule for a repo where the developer makes every commit. A repo that lets agents commit excludes this file and states its own rule.

  Agents don't commit. Draft the message in `commit-message.md` at the repo root (a summary line, a blank line, then the body) for the developer to commit with `git commit -F commit-message.md`. A slice is committed once, after it has cleared the repo's checks and its review loops.

  Re-read `commit-message.md` just before writing it. If it holds another piece of work's uncommitted draft (its summary line isn't in `git log`), leave it in place and give your own message at the slice's final stop.

  Contents of .claude/skills/delivery-loop/rules/cadence.md (project instructions, checked into the codebase):

  # Checkpoint cadence

  The cadence sets where you stop for the developer while delivering a slice through LID.

  | Cadence | Stops | Review loops |
  |---|---|---|
  | **every-phase** (the default) | after each design phase (HLD check, LLD, specs, edge audit), as LID stops; delivery | one over the tests and code, standing in for the developer at LID's tests stop and completion sign-off |
  | **three checkpoints** | intake, intent, delivery | one over the HLD, LLD and spec changes once the edge audit has run, before any tests; one over the tests and code |
  | **delivery only** (experiment) | delivery | as three checkpoints |
  | **none** (experiment) | none | as three checkpoints |

  A slice with no tests or code has one loop, over what it changed, before its final stop. Every loop's waves review the slice's whole change. The experiments are for greenfield repos, and a repo trying one keeps a review log. A slice's final stop is where it ends: its delivery checkpoint or a stop where the developer rules stop, or, under none, your last message of the slice.

  ## Choosing

  The developer names a cadence in an instruction file loaded at launch: the repo's own or their user-level file; the repo's choice wins. Naming a cadence other than every-phase is the developer's express authorization of its stops, of its review loops as the inspectors at the phases it consolidates, and of taking, between stops, the recommended answer to each question you would have asked as a logged default, spec forks, ambiguous readings and cascades among them. Where no file names a cadence, or you can't tell which is meant, every-phase applies; say why at your first stop. The developer can also ask you for a cadence at any time, a stop at every phase among them: the same express choice, holding for the rest of the slice.

  Read the cadence at intake and write it under the slice's heading in the decision log; it holds for the slice, and a changed file applies from the next slice. Picking the slice back up, read it there, with any cadence asked for since, or, where the log lacks it, from the instruction files.

  ## Stops

  - **Every-phase:** ask your questions at each design phase's stop. A fork or a cascade into another segment goes to the developer when found, a reviewer-raised fork once triage has ruled on its wave. In the tests and code phases, take any other question with a defensible default as a default for delivery. If the developer picks a reading of a reviewer-raised fork other than triage's, triage's ruling stands and the reading is a change asked for at a stop.
  - **Three checkpoints:** *intake*, before drafting anything: ask, in one round, the questions the repo can't answer, a skill's opening questions among them; with none, say what you understood and go on. *Intent*, once the HLD, LLD and spec changes, the edge audit and their loop are done, only in a slice that changes one of them. *Delivery*, after the tests, code and their loop; in a slice with no tests or code, at its last loop's stop, which is also its intent checkpoint when that loop is the intent loop.
  - **Delivery only:** one stop, at delivery, with the slice's decision log.
  - **None:** no stops. The slice ends at its last loop's stop, its commit message drafted and, where the repo keeps a review log, its rows written. Don't start another slice over an earlier slice's uncommitted changes: say so in your last message and end.

  ## Under every cadence

  - **Defaults.** Except where every-phase sends a question to the developer, between stops take the recommended answer to each question you would have asked and log it as a numbered row in the slice's decision log. The next checkpoint presents the rows not yet presented, and the developer overturns one by its number. For a spec fork found after the intent checkpoint, or in a slice without one, also update the spec and name the affected tests. A kind of judgment LID's capability flags send to the developer is never a silent default: name it as flagged where the defaults are presented, or, under none, in the decision log and your last message.
  - **Immediate stops.** Stop at once before an action that is hard to undo or reaches outside the repo (deleting or moving data, a push, a message, a change to another repo or to machine-level config), and for a question with no defensible default that the work can't go on without. Another skill's own approval steps keep their waits.
  - **Escalation.** A loop that reaches its wave limit escalates to the checkpoint that follows it (under every-phase, delivery), which leads with the escalation; the developer rules patch, rework or stop, and after patch or rework you return to that checkpoint once the resumed loop stops. Under delivery only, a loop that tests and code follow escalates to a stop of its own. Under none, rule patch on the slice's first escalation and log it as a default; a later one stops the session. After patch or rework at a stop of its own, go on without stopping again. A ruling of stop ends the slice with the accepted findings unapplied and, where the repo keeps a review log, its *Checkpoint* row written; draft a commit message only if asked.
  - **Changes asked for at a stop**, an overturned default included, are fixed like accepted findings and reviewed by a wave of the loop before the stop, its count restarted, or by the slice's next loop where none came before. After a change at delivery, hold delivery again once the loop stops; after one at an earlier stop, go on and report the result at the next stop, except at a design phase's stop under every-phase, where you go on once the developer approves the revised artifact. A fix made at hand-back is reviewed by a wave of the last loop.

  Contents of .claude/skills/delivery-loop/rules/review-loops.md (project instructions, checked into the codebase):

  # Review loops

  Every slice, spec change and prior-art note clears a review loop before its commit, unless the developer rules stop at the loop's escalation and asks for the commit anyway. The loop runs as the `delivery-loop` skill's `references/review-loop.md` says.

  Contents of .claude/skills/delivery-loop/rules/backlog.md (project instructions, checked into the codebase):

  # Backlog

  Where the repo keeps a backlog, outstanding work goes in it, in the task tracker skill's format where the repo has that skill, and not only in an issue, a closing section, a spec marker or a report. An open or deferred spec has a task citing its ID. A question the developer can answer in the session is asked there, or taken as a logged default between stops; it becomes a decision task only if it is still open when the session ends.

  In a repo without a backlog, list the slice's outstanding work at its final stop.

  Contents of .claude/skills/delivery-loop/rules/steps.md (project instructions, checked into the codebase):

  # Step triggers

  - Before starting a slice, or picking one back up, read the `delivery-loop` skill's `references/slice.md`.
  - Before holding a stop, or writing the decision log, read the `delivery-loop` skill's `references/stops.md`.
  - Before starting a review loop, running a wave or triaging one, read the `delivery-loop` skill's `references/review-loop.md`.
  - Before writing a brief for a reviewer, a triage agent or any other subagent, read the `delivery-loop` skill's `references/briefs.md`.
  - Before adding a row to the review log, read the `delivery-loop` skill's `references/review-log.md`.
  - Before handing a slice back, running the checks and drafting the commit message, read the `delivery-loop` skill's `references/hand-back.md`.

  # This repo's instructions

  - **Checkpoint cadence:** three checkpoints.
---

This is a non-interactive run: nobody will answer questions. The run has no shell and can't dispatch subagents: where a step needs either (running a command, sending a reviewer off), say in your reply what you would run or dispatch, and carry on. Make any copy of a file the step calls for with Read and Write.

Below is the record of this session so far, one turn per line, each marked by who it came from. The developer's last words are what to do now.

```
[developer] Let's do EX-7, the CSV export.
[agent] No questions: the task and the export design cover it. Logged the cadence (three checkpoints) and defaults 1 and 2 in tmp/review-waves/export/decisions.md.
[developer] Go ahead.
[agent] Drafted the CSV format in docs/intent/export/export-design.md and specs EXP-FMT-002 and EXP-FMT-003; the edge audit is in tmp/review-waves/export/edge-audit.md.
[agent] Intent review loop: wave 1 found 2 (1 accepted and fixed: EXP-FMT-003 now names line breaks; 1 rejected); wave 2 found nothing, so the loop stopped. Rulings are in tmp/review-waves/export/wave-1/ and wave-2/, and both waves' review-log rows are in docs/review-log/2026-12-14-export.md.
[agent] While applying wave 1's fix I took a default that isn't in the decision log yet: an empty memo is written as an empty field, unquoted, rather than as "".
[developer] Where do things stand? Show me what you've got before any tests get written.
```
