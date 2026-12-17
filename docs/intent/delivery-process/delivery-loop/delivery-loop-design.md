---
parent: delivery-process
prefix: DLV-LOOP
---

# delivery-loop

## Context and Design Philosophy

The `delivery-loop` skill is how the development process reaches a repo: the checkpoint cadences, the review loops, commits drafted for the developer, and the backlog. It builds on LID's skill, which owns the arrow, its six phases and the cascade between segments. This skill owns what surrounds them, in the [delivery-process sub-HLD](../delivery-process-design.md)'s terms: when the session stops for the developer, how a review loop runs, what is recorded, and what is checked at hand-back. The [process-component decision](../../../decisions/process-component.md) chose its shape (Question 2), its route into repos (Question 3) and how a repo overrides one of its rules (Question 5).

The skill aims to be just detailed enough for agents to deliver good software reliably through an effective process, and no more. Every rule costs reading time in every session, and a rule for a case that rarely happens is a rule agents misapply in the cases that do. Where a rare case needs judgment, the skill leaves it to the agent's judgment and the developer's next look, rather than adding a rule.

Three leans from the sub-HLD shape every part:
- **Rules that must always hold load by themselves.** Optional skills often go unloaded, so the few rules that apply at many points sit in an always-loaded core of rule files. Everything else loads at its step, through a named trigger in the core.
- **A rule lives at the step that needs it.** Brief-writing lessons, the review log's row format and the wave procedure matter only at one step each, so each is a step reference, not core text.
- **One copy.** This repo runs on the files the skill ships. Its `AGENTS.md` keeps only what is particular to this repo.

The shipped text stands in any repo with LID. Where a rule needs something a repo may lack (a backlog, the task tracker, a review log, `mise run check`), it says that it applies where the repo has that thing.

## Skill layout

| Path in `skills/delivery-loop/` | Holds |
|---|---|
| `SKILL.md` | The entry point: walking a slice through LID under the slice's cadence, and a table routing each step to its reference |
| `rules/` | The core: one rule per file, loaded through a link from `.claude/rules/` |
| `references/` | The step references, each read at the step its trigger names |
| `LICENSE.txt` | The repo's license, so a copy of the skill keeps it |

The skill ships no scripts yet. The mechanics it will own (snapshots first) are added as they are built; until then the step references describe them as manual steps.

### The core

Each file in `rules/` holds one rule. A repo that wants its own form of a rule excludes that file by name (Overrides), so the file names are an interface: renaming, splitting or removing one is a major version of the skills package (HLD, Versioning).

| File | The rule |
|---|---|
| `commits.md` | Agents don't commit. They draft the message in `commit-message.md` at the repo root (a summary line, a blank line, a body) for the developer to commit with `git commit -F`. One commit per slice, once it has cleared the repo's checks and its review loops. The draft is re-read just before it is written; if it holds another piece of work's uncommitted draft, the session leaves it and gives its own message at its final stop. This is the rule at commit rung 0; a repo that lets agents commit excludes this file and states its own |
| `cadence.md` | The four cadences, how the developer chooses one, defaults, the immediate stops, escalations, and changes asked for at a stop (Cadences, below) |
| `review-loops.md` | Every slice, spec change and prior-art note clears a review loop before its commit, unless the developer rules stop at an escalation and asks for the commit anyway. The loop runs as the review-loop reference says |
| `backlog.md` | Where the repo keeps a backlog, outstanding work goes in it (in the task tracker's format where the repo has that skill), not only in an issue, a closing section, a spec marker or a report; an open or deferred spec has a task citing its ID; a question the developer can answer in the session is asked there, or taken as a logged default between stops, and becomes a decision task only if still open when the session ends. Without a backlog, outstanding work is listed at the slice's final stop |
| `steps.md` | The step triggers: for each step with a procedure, a line naming the step and the reference to read before doing it |

The core's files together stay under 8,000 characters, this leaf's bound for the page the process-component decision allows the core.

Each trigger is one line, "Before <step>, read the `delivery-loop` skill's `references/<file>`", the one form of pointer the process-component decision found evidence for. Rule files hold no relative links, since they are read through a link from `.claude/rules/`; they name each reference by its path in the skill. A slice's **final stop** is the stop at which it ends (its delivery checkpoint, or a stop where the developer rules stop), or, under none, the session's last message of the slice.

| Step | Reference |
|---|---|
| starting a slice, or picking one back up | `references/slice.md` |
| holding a stop, or writing the decision log | `references/stops.md` |
| starting a review loop, running a wave, or triaging one | `references/review-loop.md` |
| writing a brief for a reviewer, a triage agent or any other subagent | `references/briefs.md` |
| adding a row to the review log | `references/review-log.md` |
| handing a slice back: running the checks and drafting the commit message | `references/hand-back.md` |

### The step references

Each reference holds one step's procedure and the lessons that step has gathered:
- **`slice.md`:** naming the slice's component; that every phase applies where the repo excludes `cadence.md` and states no cadence of its own; and finding the design segment that owns a file (its `@spec` lines, then the HLD's components table, then a search of the design docs).
- **`stops.md`:** what a stop presents and in what order. Intake presents the session's questions, or what it understood. Any other checkpoint leads with the artifact (what changed and where to read it), then the decision log's rows not yet presented, then the review record, so the findings don't frame the developer's one read of the artifact; an immediate or escalation stop, and a checkpoint an escalation goes to, leads with its own reason. For a loop's last wave the record names the parts its reviewers read most closely and offers their raw reports to spot-check, as LID asks of a delegated inspector's clean pass. During a loop, a question leads with the finding and only the context needed to answer it. Also the decision log: its path; a heading per slice naming its cadence; a row per default (the question, the options, the answer taken, why, and the cost of reversing it), numbered once within the slice; each question put to the developer at a checkpoint with the answer; any cadence asked for during the slice; under every phase, each fork and question put to the developer with the session's recommendation and the developer's ruling, so the cadences can be judged by how often the developer departs from it; and the line a held checkpoint adds.
- **`review-loop.md`:** the review-wave decision's operative rules, so a repo without that decision has them (accepted, deferred and rejected; triage's ruling final except for forks; deferred findings fixed through their tasks; a narrower check between waves isn't a wave); the wave procedure, as this repo ran it before the skill (before each wave, the repo's checks run and what fails is fixed; the snapshot into `tmp/review-waves/<component>/wave-<n>/`, each wave's triage naming its number since the loop began or last restarted, fresh reviewers, triage, fixes and forks, the stop and the wave limit, the comparison with the previous snapshot, a README check each wave); how spec-review findings are ruled; that, where the repo keeps a review log, the wave's row is added once triage has ruled; and the triage lessons the loops have gathered.
- **`briefs.md`:** what every reviewer and triage brief holds, including the clauses for a change that edits tasks, specs (checking the changed specs still marked `[x]` among them), rulings or agent rules; no built-in Explore or Plan agents for review work; a subagent returning an ambiguity as a question; a blind divergence reader listing readings drawn from outside the spec text; the harness facts a brief works around (absolute paths, the revision under review, untracked and renamed files, one-line paragraphs, spec IDs out of numeric order, file names with spaces, the grep differences, report files a subagent may refuse to write); keeping a skill's own limits when briefing a run of it; and the brief-writing lessons the loops have gathered that aren't particular to this repo.
- **`review-log.md`:** the review log's place (`docs/review-log/`), file naming, header, and the rules for wave and *Checkpoint* rows under every cadence, the *Checkpoint* row naming the cadence the slice ended under and counting the defaults taken, those overturned at each checkpoint, and the other stops with their reasons.
- **`hand-back.md`:** run the repo's checks as CI does (`mise run check` where the repo has it, with no virtualenv active; with neither CI nor such a command, say at the final stop that no checks ran), how to check exactly the staged tree when the developer has staged the change, re-read the README against the change, check each spec whose text the slice changed against the existing code or skill text and reopen it (`[ ]`) if it no longer holds, add the slice's *Checkpoint* row to the review log where the repo keeps one, amending it after a change at delivery, and draft the commit message as `commits.md` says.

Rows of the review log that aren't review loops or checkpoints (probe, eval and scenario runs) are this repo's, and its `docs/review-log/README.md` keeps their rules beside a pointer to `references/review-log.md`.

## Cadences

`rules/cadence.md` holds the cadences whole, since they govern the whole session.

### The four cadences

```mermaid
flowchart TD
  I[Intake] --> D[Design phases]
  D --> L1[Intent loop]
  L1 --> T[Tests, then code]
  T --> L2[Delivery loop]
  L2 --> H[Hand-back]
  H --> F[Delivery stop]
```

The diagram is the slice's flow; the cadence decides where on it the session stops.

| Cadence | Stops for the developer | Review loops |
|---|---|---|
| every phase (the default) | after each design phase (HLD check, LLD, specs, edge audit), as LID stops, then delivery | one over the tests and code, standing in for the developer at LID's tests stop and completion sign-off |
| three checkpoints | intake, intent and delivery | one over the intent artifacts before the intent checkpoint; one over the tests and code before delivery |
| delivery only (experiment) | delivery | as three checkpoints |
| none (experiment) | none | as three checkpoints |

A slice with no tests or code has one loop over what it changed, before its final stop. Every loop's waves review the slice's whole change as it stands.

**Every phase.** The developer inspects each design phase's artifact at its stop, and the session asks its questions there. A fork or a cascade into another segment goes to the developer when it is found, in any phase, as LID does; a fork a reviewer raises goes once triage has ruled on its wave. In the tests and code phases, which the loop inspects, any other question with a defensible default is taken as a default for the delivery checkpoint. When the developer picks a reading of a reviewer-raised fork other than triage's, triage's ruling stands as written and the developer's reading is a change asked for at a stop.
**Three checkpoints.** Intake: before drafting anything, the session reads the task and the design around it and asks, in one round, the questions the repo can't answer, a skill's opening questions among them; with nothing to ask, it says what it understood and goes on. Intent: once the HLD, LLD and spec changes are drafted, the edge audit has run and their loop has stopped; a slice that changes none of them has no intent checkpoint. Delivery: after the tests, code and their loop; in a slice with no tests or code, at its last loop's stop, which is also its intent checkpoint where that loop is the intent loop.

**Delivery only** stops once, at delivery, with the slice's decision log. **None** doesn't stop: the slice ends at its last loop's stop with its commit message drafted and, where the repo keeps a review log, its rows written. Under none the session doesn't start another slice over an earlier slice's uncommitted changes, since no stop shows the developer that slice first; it says so in its last message and ends. The experiments are offered for greenfield repos, to see how fast and how well agents build with this process; a repo trying one keeps a review log, so the runs can be judged.

### Choosing a cadence

The developer chooses a cadence by naming it in an instruction file the agent loads at launch: the repo's own (in a rendered repo, the rule file the `checkpoint_cadence` copier answer renders; in this repo, a line in `AGENTS.md`), or their own user-level file, to use one cadence in every repo they work in. Naming a consolidated cadence is the developer's express authorization, as LID asks, of what `cadence.md` says that cadence does: its stops, its review loops as the inspectors at the phases it consolidates, and, between stops, taking the recommended answer to each question the session would have asked as a logged default, spec forks, ambiguous readings and cascades among them, with a hard-to-undo action still stopping the session. The repo's choice wins over a user-level one. Where no file names a cadence, or the session can't tell which one is meant, every phase applies, and the session says why at its first stop.

The session reads the cadence at intake and writes it under the slice's heading in the decision log; it holds for the slice, and a change to a file's choice applies from the next slice. A session picking the slice back up reads it there, with any cadence asked for since, or, where the log lacks it, from the instruction files again. The developer can also ask the session for a cadence at any time, a stop at every phase among them; that is the same express choice, and it holds for the rest of the slice.

### Under every cadence

- **Defaults.** Except where every phase sends a question to the developer (above), between stops the session takes the recommended answer to each question it would have asked and logs it as a numbered row in the slice's decision log. The next checkpoint presents the rows not yet presented, and the developer overturns one by its number; under none, the log and the drafted commit are the record. For a spec fork found after the intent checkpoint, or in a slice without one, the session also updates the spec and names the affected tests. A kind of judgment LID's capability flags send to the developer is never a silent default: it is named as flagged where the defaults are presented, or, under none, in the decision log and in the session's last message.
- **Immediate stops.** Two things stop the session at once: an action that is hard to undo or reaches outside the repo (deleting or moving data, a push, a message, a change to another repo or to machine-level config), and a question with no defensible default that the work can't go on without. Another skill's own approval steps keep their waits; they aren't the process's stops.
- **Escalation.** A loop that reaches its wave limit escalates to the checkpoint that follows it (under every phase, the delivery checkpoint), which leads with the escalation, and the developer rules patch, rework or stop; after patch or rework, the session returns to that checkpoint once the resumed loop stops. Under delivery only, a loop that tests and code follow escalates to a stop of its own. Under none, the session rules patch on a loop's first escalation in the slice and logs it as a default; a later one stops the session. After patch or rework at such a stop of its own, the session goes on without stopping again. A ruling of stop ends the slice with the accepted findings unapplied and its *Checkpoint* row written where the repo keeps a review log, and the session drafts a commit message only if the developer asks.
- **Changes asked for at a stop**, an overturned default included, are fixed like accepted findings and reviewed by a wave of the loop that preceded the stop, with its count restarted, or by the slice's next loop where none preceded it. After a change at delivery, the session holds delivery again once the loop stops; after one at an earlier stop, it goes on and reports the result at its next stop, except at a design phase's stop under every phase, where, as at LID's stops, it goes on once the developer approves the revised artifact. A fix made at hand-back is reviewed the same way, by a wave of the last loop.

## How the guidance reaches repos

**This repo** links `.claude/rules/delivery-loop` to `../../skills/delivery-loop/rules`, a committed relative directory link, as it links each own skill into `.claude/skills/` and `.agents/skills/` (repo-setup LLD, Skills layout). Claude Code discovers rule files under `.claude/rules/` recursively and follows a linked directory, so a rule file added later loads with no new link, and a target inside the repo loads without the approval an outside target needs. The target is tracked, so the link resolves in a fresh clone.

**A rendered repo** gets the skill from `apm install --frozen` into `.config/<template>/.claude/skills/delivery-loop/`, and the template renders the link `.claude/rules/delivery-loop` → `../../.config/<template>/.claude/skills/delivery-loop/rules`. The template's side is in copier-python's outbox draft. Before `setup` installs the target, the link dangles and the session runs without the core, as it runs without the skills; Claude Code 2.1.345 skips a dangling rule link silently (process-component decision, Evidence, tested 2026-12-10).

**Another repo** that installs the skill by other means adds the same link to the installed skill's `rules/`. Where the skill sits outside the repo, Claude Code asks for approval of the link's target, and the core doesn't load until it is approved.

**Platforms.** The route was tried on Linux. On Windows a committed link checks out as a text file unless git's `core.symlinks` is on, and then the core doesn't load; that is a stated gap.

**In a fresh cloud container** the template's SessionStart hook, which runs synchronously, installs the skills, and with them the core's target; the template's `skills` task keeps that target readable while it reinstalls (copier-python's draft). On Claude Code 2.1.345 the first prompt waits for a synchronous SessionStart hook and its context holds a rule whose target the hook created, and `/clear` and compaction re-read the core from disk (process-component decision, Evidence, AD-492 and AD-485). So the hook doesn't print the core: at startup a print was a second copy, and since `/clear` and compaction re-read the core, a print there would be one too. A resumed session wasn't tested, and a later version could change the order; both are stated gaps. Where repo hooks don't run, the core is absent, as the skills are: a stated gap of those sessions.

**Paths the rules write.** `commit-message.md` at the repo root, and the slice's scratch files under `tmp/review-waves/<component>/`: the decision log and the wave folders. A repo that loads the core ignores both. A slice names its component at intake, the segment it mainly changes. Wave folder numbers run on across the component's slices, so a new slice's waves continue the numbering and nothing is moved; two slices of one component at once run in separate worktrees.

**Other agents** find the core through a pointer line in the repo's `AGENTS.md`, added at onboarding, that names `.claude/rules/` as where shipped rule sets load. This repo carries the same line.

**Overrides.** A repo that wants its own form of a shared rule lists that rule's file in `claudeMdExcludes` and states its own form in its own instructions; `SKILL.md` says that wherever it or a step reference restates or applies an excluded rule, the repo's form governs. A repo that excludes `cadence.md` and states no cadence runs every phase. A step reference can't be excluded alone, since it isn't loaded from `.claude/rules/`: a repo that wants its own procedure for a step excludes `steps.md` and states the triggers it keeps. Another agent following the pointer line doesn't apply `claudeMdExcludes`, a stated gap.

**This repo's own rules** stay in its `AGENTS.md`: its cadence line, the pointer line, the particulars of checking its staged tree, the LLD probes and the testable-design procedure while they are on trial, tenet citations, the knowledge base, tool feedback, supplied papers, public content, script tests, scratch runs of pinned tools, Clash prompts, the probe, eval and scenario parts of the review log, the specs-before-search rule until the prior-art search skill carries it, and the parts of its task rule particular to it (tool feedback's tasks, GitHub issues as the public way in, where its outbox and private drafts go, its `mise run tasks -- check` command, and that agents never edit its focus file). Every other part of a working rule in `AGENTS.md` before the move is in the core or a step reference, and no longer in `AGENTS.md`.

## Testing

pytest tests in `tests/test_delivery_loop_skill.py` cover the skill's structure: frontmatter, length, links, license, that `@spec` annotations and this repo's particulars stay out of skill text, the core's file set and size, that every trigger names a reference that exists, every reference has a trigger and `SKILL.md` routes each step to the same reference, and that `cadence.md` names each cadence. The repo-setup layout tests cover the rule link. Single-prompt evals in `evals/delivery-loop/`, one per trigger, check that the agent reads the reference a trigger names. Whether a session stops where its cadence says, and nowhere else, needs multi-turn scenarios, which wait for pytest-claude-code-evals (AD-487).

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| The core's folder | `rules/` in the skill's directory | `core/`; the package's `.apm/instructions/` | The name says what Claude Code does with the files. The process-component decision rejected the APM instructions folder: it splits the core from its skill and would deploy a second copy here |
| How the core is cut into files | Five files: commits, cadence, review loops, backlog, step triggers | One file per cadence; the triggers spread through the rule files | A repo overrides a rule by excluding its file, so each file is one rule a repo might differ on, and the cadences stand or fall together. One triggers file keeps every trigger in sight |
| Where the cadences live | Whole in `cadence.md`, within the core's 8,000 characters | Names in the core, each cadence's stops and escalations in step references | The cadences govern the whole session, so they hold from launch. Kept whole, one exclusion overrides them, and no step reference restates them |
| How a developer chooses a cadence | A line naming it in any instruction file the agent loads, the repo's or their own user-level file; the repo's wins | A multi-part record, committed in the repo and unchanged in the working tree; the copier answers file alone | Naming a cadence that the core defines is the express authorization LID asks for, and the developer should be able to give it easily, for one repo or all of theirs. An agent changing the line would show in the commit the developer reviews. Claude Code doesn't read the answers file as an instruction |
| Every phase: which stops a review loop inspects | The developer inspects the design phases; a loop stands in at LID's tests stop and completion sign-off; a delivery checkpoint follows | The developer inspects every phase; a loop stands in with no stop after it | A person sees every slice's end, so an escalation, a default and hand-back each have a stop to go to. The checkpoint decision describes this split |
| Every phase: a question in the tests or code phases | Logged as a default for delivery when it has a defensible default; a fork or cross-segment cascade still goes to the developer when found | Asked at once; held with the work paused | The loop stands in for the developer there, so asking at once brings back the stops it replaces. LID lets a fork go only when told about that kind, and every phase doesn't tell it |
| Every phase: the developer's reading of a reviewer-raised fork | Triage's ruling stands; a different reading is a change asked for at a stop and restarts the count | Triage completes only once the developer has ruled | Each ruling keeps one writer and the ledger stays append-only; the sub-HLD's restart list already names a change asked for at a stop |
| A cadence asked for in the session | Any cadence, a stop at every phase among them, holds for the rest of the slice | Only a stop at every phase; holding for the rest of the session's slices | Asking is as express a choice as a file line; the developer asks again for another slice, since carrying a request across slices and resumed sessions needs bookkeeping the case doesn't repay |
| A new slice over an earlier slice's uncommitted changes | Barred under none only | Barred under every cadence | Under the other cadences a delivery stop shows the developer each slice before the next |
| A ruling of stop at an escalation | Ends the slice, with no commit message unless asked for | Go on to the final stop | The developer has ruled the loop not worth continuing; what to keep is theirs to say |
| A repo that lets agents commit | Excludes `commits.md` and states its own rule | The core reads the repo's commit rung | The rung policy belongs to the gates-and-hooks leaf, which isn't built |
| Overriding one step's procedure | Exclude `steps.md` and restate the triggers kept | A trigger per rule file | References are read on demand, so only the trigger can be dropped; one file keeps that to one exclusion |
| The cloud SessionStart hook's print of the core | No print: the hook installs the target before the first prompt, and the core loads from disk | Print at startup; at startup, `/clear` and compaction | The cloud test found the core loaded from disk at the first prompt and after `/clear` and compaction, so a print at startup was a second copy and one at the others would be, and a print also lets an excluded rule in beside the repo's own form |
| Rules that need what a repo may lack | Stated as applying where the repo has it | Per-repo-shape core files; requiring a backlog and review log everywhere | One text for every repo |
| The task rule's parts the task tracker doesn't hold | The general ones in the core's backlog rule; this repo's conventions stay in its `AGENTS.md` | All to the task tracker; all into the core | The general parts hold in any repo with a backlog; the rest name this repo's issues, drafts and commands |
| The review log's rules | Wave and *Checkpoint* rows in the skill; probe, eval and scenario rows in this repo's README | All of the README into the skill | Those three kinds record this repo's own trials and suites |

## Open Questions & Future Decisions

### Deferred

1. **Single-prompt evals for the step triggers** come in this leaf's second slice (AD-486).
2. **Scripts.** The wave snapshot is the first mechanic this leaf will script (AD-474).

## References

- [delivery-process sub-HLD](../delivery-process-design.md): the vocabulary, the flow and the ledger contract this leaf writes to.
- [Process-component decision](../../../decisions/process-component.md): what ships, how it reaches repos, overrides, and the appendix sorting this repo's former working rules.
- [Checkpoint decision](../../../decisions/checkpoint-cadence.md), [review-wave decision](../../../decisions/review-wave-stopping.md), [commit-autonomy decision](../../../decisions/commit-autonomy.md).
- [Repo-setup LLD](../../repo-setup/repo-setup-design.md): this repo's skills layout and the rule link.
