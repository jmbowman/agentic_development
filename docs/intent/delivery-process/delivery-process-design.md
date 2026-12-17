---
parent: high-level-design
prefix: DLV
---

# Delivery process

## Problem

The development process around LID is made of slices walked through the arrow, checkpoints for the developer, review loops with separate triage, a review log, and commits drafted for the developer. It is written as prose: the `delivery-loop` skill's rules and step references, backed by decision docs. Process rules in prose are the ones agents skip; general prose rules showed no effect over control, while a specific rule at the point of failure did ([synthesis principle 1](../../prior-art/2026-11-10-agentic-development-process-synthesis.md#cross-cutting-design-principles)). Counting waves, snapshotting trees, writing log rows and checking that a review saw the final tree are mechanics a script does more reliably than an agent. And prose reaches a repo rendered from a template only through the skill, so a mechanic that stays prose stays as unreliable there as here.

The mechanisms planned to fix this (a review ledger, a stop check, coded dispatch, triage, gates and test-evidence checks) all read or write the same few things: the slice, its review loops and waves, their findings, and the rulings on them. Designed one at a time, each would define its own version of those, and a change to one would cascade across segment boundaries into the others.

## Approach

This sub-HLD holds what the mechanisms share, and each mechanism is a leaf beneath it ([process-component decision](../../decisions/process-component.md), Question 1). It defines:
- a **vocabulary** that every leaf uses with one meaning (Vocabulary);
- the **flow** of a slice from intake to commit, and the leaf that owns each step (Flow);
- the **review ledger's records**, the contract the leaves read and write (Ledger records).

It owns no specs; its leaves do. A leaf is designed when its mechanism is built, and not before. Until then, the step it will own runs as prose: the shipped `delivery-loop` skill's always-loaded rules and step references, which this repo and rendered repos run on as one copy (HLD, Process guardrails).

The process builds on LID and doesn't replace it. LID owns the arrow, its six phases and the cascade between segments. This subtree owns what surrounds them: when the session stops for the developer, how each phase's output is reviewed in the developer's place, what is recorded, and what is checked before a commit or a pull request.

## Vocabulary

The HLD's glossary defines *checkpoint cadence* and *rule file*; the terms below are this subtree's, and each leaf uses them as defined here.

- **Slice:** one change walked through LID once and committed once: all or part of one task, or a few tasks too closely bound to split. Every slice clears a review loop before its commit.
- **Phase:** one of LID's six steps: HLD check, LLD, EARS specs, edge audit, tests and code.
- **Checkpoint:** a stop for the developer that the slice's checkpoint cadence places in its flow: under every phase, LID's stops after the design phases (HLD check, LLD, specs and edge audit), which the developer inspects, and a delivery checkpoint, the slice's final stop (a phase stop a review loop inspects in the developer's place is neither a checkpoint nor a stop; see *Review loop*); intake, intent and delivery under three checkpoints ([checkpoint decision](../../decisions/checkpoint-cadence.md)); delivery under delivery only; none under none. A checkpoint is named by its place in the flow: a phase, or intake, intent or delivery.
- **Immediate stop:** a stop outside the checkpoints, which every cadence keeps: an action that is hard to undo or reaches outside the repo, or a question with no defensible default that the work can't go on without.
- **Escalation stop:** under the delivery-only and none cadences, a stop outside the checkpoints for an escalating loop: under delivery only, a loop that runs before tests and code; under none, a loop's second or later escalation in the slice ([checkpoint decision](../../decisions/checkpoint-cadence.md#other-repos)).
- **Stop:** any point at which the session waits for the developer: a checkpoint, an immediate stop, an escalation stop, or, under every phase, LID's own pause for a fork or a cascade into another segment when it is found. Another skill's own approval steps keep their waits under every cadence, but they aren't the process's stops: they aren't recorded as *stop* entries or counted in the *Checkpoint* row.
- **Default:** under any cadence but every phase, the recommended answer a session takes, between stops, to a question it would otherwise have asked the developer. It is recorded with the question, the options, the reason and the cost of reversing it, and presented at the next checkpoint, where the developer can overturn it; under none, the defaults reach the developer in the slice's decision log and its *Checkpoint* row in the review log. An immediate or escalation stop leads with its own reason and need not present them. Under every phase, the session asks instead: at the phase's checkpoint, or, for a fork or a cascade into another segment, when it is found, as LID does. The one exception is a question that is neither a fork nor a cascade into another segment, raised in the tests or code phases, which a review loop inspects under every phase: the session takes it as a default for the delivery checkpoint when it has a defensible default.
- **Decision log:** a slice's record of what was settled without a ledger mechanism: the cadence the slice runs under, its defaults, numbered once within the slice, each question put to the developer at a checkpoint with the answer, any cadence the developer asks for during the slice, and, under every phase, each fork and question put to the developer with the session's recommendation and the developer's ruling.
- **Review loop:** waves over one change until triage accepts nothing to fix now, or until the wave limit escalates. Under the cadences that take defaults (three checkpoints, delivery only and none), a slice has a loop over its intent artifacts (the HLD, LLD and spec changes) when it changes any, and a loop over its tests and code when it has them. Under every phase, a slice has one loop over its tests and code when it has them, which inspects LID's tests stop and completion sign-off in the developer's place, and none before the design phases' stops, where the developer inspects its intent artifacts. Under any cadence, a slice with no tests or code, such as a prior-art note, a change to other docs or, under every phase, a change to intent artifacts alone, has one loop over what it changed.
- **Wave:** one pass of a loop: fresh reviewers over the whole change as it stands, fixes included, then triage of their findings, then the accepted fixes ([review-wave decision](../../decisions/review-wave-stopping.md)).
- **Reviewer:** a fresh subagent that reviews the change through one lens and reports findings.
- **Lens:** what a reviewer looks for: a method with a closed list of defect types.
- **Finding:** one problem a reviewer reports, at a location in the change, with its evidence.
- **Triage:** the ruling on a wave's findings, by an agent that is neither a reviewer nor the change's author, given the change's intended uses.
- **Accepted, deferred, rejected:** triage's three rulings on a finding: fix now, record as a backlog task, or not worth it for the change's intended uses. Only an accepted finding leads to another wave.
- **Fork:** a finding or question that chooses between two readings of intent. Triage names the reading it recommends for a finding; the session names it for a fork it finds itself, while drafting, in the edge audit or while writing tests or code. Under any cadence but every phase, the session takes that reading as a default; under every phase, the fork goes to the developer when it is found, as LID does. A fork whose recommended reading changes the artifact counts as accepted.
- **Wave limit:** the loop escalates instead of starting its sixth wave since it began or last restarted.
- **Escalation:** a loop paused at its wave limit, with that wave's accepted findings unapplied, for the developer to rule patch, rework or stop at the checkpoint that follows, or at an escalation stop. Patch or rework restarts the wave count. Under the none cadence, the session itself rules patch on a loop's first escalation in the slice, as a default.
- **Ruling:** a recorded decision: triage's on a finding, triage's on whether a wave accepted anything to fix now, or the developer's on a default, a fork or a cross-segment cascade put to them when found, a question put to them at a checkpoint, an escalation, or a change asked for at a stop.
- **Content hash:** a hash of the tree a wave reviewed. How far a loop's stop holds once that tree changes is the *Convergence holds for one tree* invariant (Ledger records).
- **Review ledger:** the records of slices, loops, waves, reviewer runs, findings, defaults, the developer's rulings and stops (Ledger records).
- **Review log:** the table of review waves, checkpoints, probe runs, eval runs and scenario runs in `docs/review-log/` ([README](../../review-log/README.md)). It is written by hand until the review-ledger leaf generates it from the ledger.
- **Hand-back:** the end of a slice's work before its final stop (under none, before the slice ends), where the repo's checks run on the tree the last wave reviewed, the README is re-read against the change, and each spec the slice changed is checked against the code or skill text it specifies.
- **Gate:** a check of the result that blocks a commit or a pull request ([enforcement decision](../../decisions/enforcement-model.md)).
- **Commit rung:** how far an agent may take a change toward the default branch: 0, the developer commits; 1, an agent commits on a work branch; 2, an agent opens pull requests; an agent never merges ([commit-autonomy decision](../../decisions/commit-autonomy.md)).

## Target Users

- **The developer**, who rules at checkpoints, reads the review log and commits at rung 0. They need few, predictable stops, and every question settled without them visible at the next checkpoint.
- **The session delivering a slice**, which walks LID, runs the review loops, takes and logs defaults, and drafts the commit message. It needs each step's procedure at that step and the mechanics done for it.
- **Reviewer and triage subagents**, which know only their briefs. They need briefs that carry the earlier rulings, and a verdict format a script can check.
- **Developers of rendered repos**, who get the process through the `delivery-loop` skill and choose their repo's checkpoint cadence.
- **Whoever judges the process** (the wave limit, the cadences, each lens), who needs the ledger's data rather than recollection.

## Goals

- Every slice clears a review loop before its commit, and the tree the last wave reviewed is the tree that ships.
- Every question the session settled itself reaches the developer at the next checkpoint, as a numbered row they can overturn, or, under the none cadence, in the slice's decision log.
- The mechanics a script can do or check (snapshots, wave counts, review-log rows, the stop and escalation result, whether a review saw the final tree) move into code as their leaves are built.
- Each loop leaves the data to judge and tune the process: waves to stop, yield per lens, forks per slice, overturned defaults and overhead by change size.
- The process runs the same here and in rendered repos, from one copy, and degrades gracefully where a repo's own hooks can't be installed (HLD, Process guardrails).

## Non-Goals

- **A phase state machine.** Order is not enforced; results are checked ([enforcement decision](../../decisions/enforcement-model.md)).
- **Replacing LID's phases or cascade.** Leaves add records, checks and procedures around LID's walk, never a second definition of it.
- **Work outside a slice.** A session wrap-up, and any skill with its own approval steps, keeps them under every cadence.
- **Designing leaves ahead of their build.** A leaf is written by the slice that builds its first mechanism.

## Tenets

The HLD's tenets apply; tenet 10 (compute what can be derived, store only facts and rulings) and tenet 7 (self-contained skills) bear on every leaf. Three leans are specific to this subtree, ordered so that the higher wins:

1. **Check the result, not the order.** A guardrail checks what a step produced, at commit or pull-request time, rather than blocking the order in which work is done.
2. **Code does the mechanics, agents the judgment.** A step a script can do or check is done by a script; prose rules cover only what needs judgment.
3. **A rule lives at the step that needs it.** Guidance one step needs loads at that step; the always-loaded core holds only rules that apply at many points or must hold even if the skill is never opened.

## System Design

### Flow

A slice runs from intake to commit. The slice's checkpoint cadence decides which checkpoints the flow has. The diagram shows the three-checkpoint cadence, its checkpoints and its review loops. Under every phase the checkpoints are instead the design phases' stops, which the developer inspects, and the delivery checkpoint; the session asks its questions there or, for a fork or a cross-segment cascade, when it is found, and the review loops are as *Review loop* says; under the other cadences the session takes and logs defaults between checkpoints.

```mermaid
flowchart TD
  A[Intake] --> B[Design: HLD, LLD, specs, edge audit]
  B --> C[Intent review loop]
  C --> D[Intent checkpoint]
  D --> E[Tests, then code]
  E --> F[Delivery review loop]
  F --> G[Hand-back checks]
  G --> H[Delivery checkpoint]
  H --> I[Commit, at the repo's rung]
```

A slice that changes no HLD, LLD or spec has no intent loop or checkpoint; its design steps still run, as LID requires, and find nothing to change; a slice with no tests or code ends when its last loop stops, which is where its delivery checkpoint falls. Each review loop runs the same way:

```mermaid
flowchart TD
  S[Snapshot the change] --> R[Reviewers, one lens each]
  R --> T[Triage rules each finding]
  T --> K{Stop check}
  K -->|accepted findings| X[Apply fixes]
  X --> S
  K -->|nothing accepted| P[Loop stops]
  K -->|sixth wave due| Q[Escalate]
```

Triage's deferred findings become backlog tasks, and, under any cadence but every phase, its forks become defaults in the decision log; neither holds the loop. An escalation goes to the checkpoint that follows the loop, where the developer rules patch, rework or stop. Under the experimental cadences an escalation may instead be an escalation stop, or a patch the session rules itself, as the checkpoint decision's Other repos section says.

Each step has one owning leaf. The last column says how the step runs today: as the `delivery-loop` skill's prose, where its owning leaf hasn't built the mechanism yet.

| Step | Owning leaf | How it runs today |
|---|---|---|
| The cadence, checkpoints, defaults and decision log; the walk of a slice through LID | `delivery-loop` | the skill's cadence rule and its slice and stops references |
| The review-loop procedure and the conventions of reviewer and triage briefs, as the session follows them | `delivery-loop` (step references) | the skill's review-loop and briefs references |
| Snapshots of each wave's tree | `delivery-loop` (script) | by hand, as the skill's review-loop reference says |
| Hand-back checks and the drafted commit message | `delivery-loop` | the skill's commits rule and hand-back reference |
| Which lenses a wave dispatches, and to which parts of the change | review orchestration (lenses, dispatch plan) | the author's choice in each brief |
| The reviewers' verdict format and its validation | review orchestration | free-form findings |
| Triage: verifying each finding at its location, removing duplicates, ruling, and routing a finding to the arrow level it concerns | review orchestration | a triage subagent's brief, as the skill's review-loop reference says |
| The records of each slice's loops, waves, findings and rulings | review ledger | each wave's hand-written `triage.md` and the decision log |
| The stop, continue or escalate result | review ledger (stop check) | the author's count of waves |
| The review log and overhead reports | review ledger (generated) | hand-written review-log rows |
| Reviewer output and content hashes captured outside the agent's reach | gates and hooks | not captured |
| The commit and pull-request gates, the commit-rung policy and sealed commit messages | gates and hooks | the developer reviews and commits (rung 0) |
| That each added test failed on the base tree, and that the green survives a re-run with only the source changes | test evidence | review, and the developer at delivery |
| That the tests citing a spec ran and passed | LID's traceability tooling, outside this subtree (AD-190); test evidence reads its result | `mise run lid` and the test run in `mise run check` |

### Leaves

Each leaf is a folder under `docs/intent/delivery-process/`, written when its first mechanism is built. The tasks listed are the open ones that build each leaf, as the [process-component decision](../../decisions/process-component.md) assigns them. The [`delivery-loop` leaf](delivery-loop/delivery-loop-design.md) is written; the others are not yet. Each leaf designs its own scripts, and they all ship in the `delivery-loop` skill (the decision's Question 2), so a mechanism reaches rendered repos with the skill.

| Leaf | Folder | Spec prefix | Owns | Tasks |
|---|---|---|---|---|
| `delivery-loop` | `delivery-loop/` | `DLV-LOOP` | The shipped `delivery-loop` skill: its always-loaded core, its entry point, the procedure for each step, the scripts for the mechanics no other leaf owns, and how the guidance reaches repos, this one included | AD-486 (first slice), AD-239; the copier-python outbox drafts that load the core in rendered repos and offer the `checkpoint_cadence` question, and that later make three checkpoints its default |
| review ledger | `review-ledger/` | `DLV-LEDGER` | The ledger's storage and schema within the contract below, the generated review log, the stop and escalation check, and overhead reports | AD-163, AD-164, AD-415 |
| review orchestration | `review-orchestration/` | `DLV-REVIEW` | Lenses, the dispatch plan, the verdict format and its validator, triage and routing findings up the arrow; its document mode is the review of LID's design phases | AD-175, AD-176, AD-177, AD-178, AD-214 |
| gates and hooks | `gates-and-hooks/` | `DLV-GATE` | The sandbox baseline for gate state, the hooks that record state into it, the advisory earned-stop hook, the commit and pull-request gates, the commit-rung policy and sealed commit messages, and how Claude Code hooks reach consumer repos | AD-152, AD-160, AD-165, AD-188, AD-191, AD-192, AD-193, AD-215 |
| test evidence | `test-evidence/` | `DLV-EVID` | The checks that each added test citing a spec failed on the base tree, and that the green survives a re-run with only the source changes; it reads the traceability tooling's result that tests citing a spec ran and passed (AD-190) | AD-181, AD-181.1, AD-182, AD-183 |

Trials, evals and rulings that bear on a leaf without building it (the reviewer eval corpus, the cross-model trial, the commit-rung ruling and others the decision lists) keep their own scope; the leaf reads their results when it is designed.

### Ledger records

The review ledger is the one record of what each slice's review loops did and what was ruled. Its records are the contract between the leaves: a leaf writes the kinds and fields the table gives it, and reads the others' without restating them. The fields named here are those a leaf other than the writer reads. The table groups fields by the record they describe, not by when they are written: a field written later than its record, or by another writer, is appended as an entry of its own that names the record it describes (see the invariants below). The review-ledger leaf decides how the records are stored, the names and types of their fields, the fingerprint's algorithm, and any further field that only its own readers use.

| Kind | Holds | Written by | Read by |
|---|---|---|---|
| slice | Its ID, the tasks it works on, its component, the cadence read at intake, its base commit | `delivery-loop`, at intake | review ledger (review log, overhead reports); gates and hooks (which slice a commit closes) |
| loop | Its slice; its focus (the intent artifacts, the tests and code, or another change), while its waves review the slice's whole change as it stands; and the change's intended uses | `delivery-loop`, when the loop starts | review orchestration (dispatch plan, triage); review ledger (stop check) |
| wave | Its loop; its number since the loop began; the content hash and paths of the tree it reviewed; triage's tokens and time; triage's ruling on whether it accepted anything to fix now | review orchestration; the content hash by a gates-and-hooks hook where hooks run | review ledger (stop check, review log); gates and hooks (pull-request gate); `delivery-loop` (the next wave's briefs) |
| reviewer run | Its wave; its lens; the parts of the change dispatched to it; its tokens and time; whether its verdict passed validation; the parts of the change it reports having read; its raw output and the content hash of what it reviewed | review orchestration; the raw output and content hash by a gates-and-hooks hook where hooks run | review ledger (yield and cost per lens, review log); gates and hooks (pull-request gate: which paths a review saw); `delivery-loop` (the next wave's briefs: what was left unread) |
| finding | Its reviewer run; an ID that stays fixed within the slice; its defect type; its location (a path and an address within it) and the quoted text; its claim and evidence; its fingerprint; whether triage verified it at its location; the finding it duplicates, when triage merges it into another; triage's ruling; the reason for a rejection; the recommended reading for a fork; the arrow level it was routed to; the task ID for a deferral | review orchestration (the reviewer's verdict, and triage's fields); `delivery-loop` (the deferral's task ID, once it creates the task) | review ledger (counts after removing duplicates, yield per lens); `delivery-loop` (later briefs list rejected and deferred findings; the stop's summary) |
| default | Its slice; its row number; the question, the options, the answer taken, the reason and the cost of reversing it; whether it settles a fork, with the finding it settles when a reviewer raised it, and the phase the fork was found in; the escalation it rules on, for the session's patch ruling under the none cadence | `delivery-loop` | `delivery-loop` (the stop's table); review ledger (the stop check's restarts and second escalations, the *Checkpoint* row, forks per slice) |
| developer ruling | What it rules on (a default; a fork, naming its finding when it has one and otherwise giving its question and readings, or a cascade into another segment, put to the developer when found under every phase; a question put to the developer at a checkpoint; an escalation; or a change asked for at a stop), or a request for a cadence during the slice; the phase a fork was found in; the ruling (kept or overturned; the reading chosen; the answer given; approved or not; patch, rework or stop; the change asked for); under every phase, the reading or answer the session recommended, for each fork and question put to the developer (for a reviewer-raised fork, triage's recommendation, already the finding's own field); the stop it was given at, or, for a request for a cadence made between stops, the point in the slice at which it took effect | `delivery-loop`, from the developer's words | review ledger (the stop check's restarts, the *Checkpoint* row, forks per slice, the judgment of cadences); gates and hooks (an escalated loop ruled stop); `delivery-loop` (later briefs give earlier rulings) |
| stop | Its slice; which checkpoint it was, named by its place in the flow, or, for a stop outside the checkpoints, its kind (an immediate stop, an escalation stop, or LID's pause for a fork or a cross-segment cascade under every phase) and reason; the defaults it presented | `delivery-loop` | review ledger (the *Checkpoint* row, overhead reports) |

The cadence a slice ran under is not a field either: it is the cadence read at intake, or, from a developer's request for a cadence on, the cadence requested. A wave's restart number, whether it escalated, and a loop's place against the wave limit are not fields: the stop check computes them from the waves' numbers, triage's rulings on the waves, and the rulings that restart a count (the developer's patch or rework, an overturned default or another change asked for at a stop, a reading other than triage's recommended one chosen for a reviewer-raised fork put to the developer, and the session's patch default under the none cadence). The review log and the pull-request gate take these values from the stop check. A reading the developer chooses for a fork leaves the wave's triage ruling as written.

The records keep these invariants:
- **Append only.** An entry isn't changed once written. A field written later than its record, or by another writer, is a new entry naming the record it describes: triage's rulings on a finding and on a wave, a deferral's task ID, and what a hook captures. A later ruling is likewise a new entry naming what it rules on. A wave's triage ruling is written once triage is complete, and a wave without one is still in triage, so it can't stop its loop.
- **Rulings stored, the rest computed** (HLD tenet 10). The ledger holds facts and rulings. The counts, the stop, continue or escalate result, a loop's place against the wave limit, the review log and the overhead reports are computed from it. Triage's ruling on a wave is stored, because it is a judgment, not a value that follows from the findings.
- **Convergence holds for one tree.** A loop's stop applies to the content hash its last wave reviewed; any change to the paths in scope voids it, unless a later loop of the slice reviewed those paths as they now stand and has stopped.
- **Stable IDs.** Findings and defaults keep their IDs for the life of the slice, so rulings, briefs and stops can cite them.
- **One writer per field.** A field a hook can capture (a reviewer's raw output, a content hash) has the hook as its writer and lies outside what the agent can write, where hooks run. Where they don't, the agent writes it, and a gate that reads it checks state the agent could have written (HLD, Process guardrails).
- **What a gate reads reaches it.** The records a CI gate reads travel with the change they describe.

The review log's probe, eval and scenario rows aren't review loops, and the contract doesn't cover them; the review-ledger leaf decides whether they become records or stay hand-written rows. The test-evidence checks' results aren't ledger records either: the gates run those checks afresh, with the base commit's configuration.

### Segments cited

These segments stay where they are, and the leaves cite them:
- **[Task tracker](../task-tracker/task-tracker-design.md).** A deferred finding becomes a task in its format, and the always-loaded rule that outstanding work goes in the backlog applies where a repo keeps one. A finding's task ID names a task the tracker lints.
- **[Session wrap-up](../session-wrap-up/session-wrap-up-design.md).** It runs at the end of a session rather than a slice, and keeps its own approval steps under every cadence.
- **[Subagent notes hooks](../subagent-notes/subagent-notes-design.md).** They collect reviewers' and triage's process notes without changing their reports, which the verdict format needs to stay as briefed.
- **[LLD probes](../lld-probes/lld-probes-design.md).** On trial in this repo, where they run in the design steps of a slice that drafts or revises a leaf LLD, and each run is a review-log row. A probe the trial keeps moves into the `delivery-loop` skill.
- **[Interactive evals](../interactive-evals/interactive-evals-design.md).** The multi-turn scenarios that check a session stops where the slice's cadence says, and nowhere else, are written against them.

## Key Design Decisions

- **One sub-HLD over a leaf per mechanism.** The process's parts share one data model, so the model has one home above the leaves, and each mechanism is a leaf sized like the repo's other segments. *Alternatives:* separate components under the HLD, with the shared records specified by whichever wrote them first (most changes to the records would cascade across segments); one leaf LLD for the whole process (a few hundred specs, too many for one probe or review to read whole). ([Decision](../../decisions/process-component.md), Question 1.)
- **The ledger's record kinds and cross-leaf fields are defined here, their storage in the review-ledger leaf.** Every leaf reads or writes the records, so defining them in one leaf would make each change to them a cascade into the others. *Alternatives:* a full schema here, with format, field names and file layout (it would bind the review-ledger leaf before its own reading of the candidate tools it borrows from); record kinds only, with every field left to that leaf (the stop check, triage and the pull-request gate would wait on its design to know what they read).
- **Defaults, the developer's rulings and stops are ledger records.** The *Checkpoint* row, the overhead reports and the judgment of the cadences read them beside the waves, and the review log is generated from the ledger. *Alternative:* a separate decision-log file per slice outside the ledger (the counts would be kept by hand, or parsed from prose).
- **The test-evidence checks' results stay out of the ledger.** The gates run those checks afresh with the base commit's configuration, so a ledger copy would only add agent-writable state that CI recomputes.
- **A process rule on trial stays the trialling repo's rule.** It moves into the `delivery-loop` skill only once its trial keeps it, by its own decision; while a trial changes a shipped rule, the repo overrides that rule the way a consumer would. The LLD probes and the testable-design procedure are on trial now. ([Decision](../../decisions/process-component.md), Question 1.)

## Success Metrics

The process is measured from the ledger, the review log and the repo's history ([synthesis, evaluation](../../prior-art/2026-11-10-agentic-development-process-synthesis.md)):
- **Escapes per slice,** defects found after a review loop stopped (by an eval, a later loop, the developer or a fix commit), the main outcome;
- **waves to stop,** and the share of a loop's review tokens spent after its first wave;
- **yield per lens,** accepted findings and tokens per lens;
- **forks per slice,** and the phase each was found in; forks found in code review are intent gaps that escaped the design steps;
- **overturned defaults** per checkpoint, by kind;
- **overhead by change size,** the waves, tokens, time and stops a slice cost against the lines, files and specs it changed.

Signs the design is failing: escapes per slice don't fall as leaves are built; loops often reach the wave limit; a kind of default is often overturned, which moves it back to being asked; or small slices cost disproportionately, which reopens whether every change walks the full arrow (AD-415).

## Open Questions

1. **Where the ledger's records live.** A CI gate reads them, so they travel with the change, while the hook-captured fields sit in a directory the agent can't write, which is local to the machine. The review-ledger and gates-and-hooks leaves settle this together, once the sandbox baseline shows whether protected paths hold (AD-160); AD-163 carries it, with AD-165 and AD-193.

## References

- [Process-component decision](../../decisions/process-component.md): this subtree's boundary, its leaves, what ships and how it reaches repos.
- [Checkpoint decision](../../decisions/checkpoint-cadence.md), [review-wave decision](../../decisions/review-wave-stopping.md), [enforcement decision](../../decisions/enforcement-model.md), [test-first decision](../../decisions/test-first.md), [commit-autonomy decision](../../decisions/commit-autonomy.md).
- [Process synthesis](../../prior-art/2026-11-10-agentic-development-process-synthesis.md): the stages, the candidate tools each leaf borrows from, and the evaluation plan.
- [Review log README](../../review-log/README.md): the review log's rows and columns.
