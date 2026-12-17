---
id: AD-486
title: Build the delivery-loop skill's first slice from this repo's process rules
status: Done
assignee: []
created_date: '2026-12-10T13:11:39Z'
updated_date: '2026-12-17T16:41:22Z'
labels: []
milestone: m-6
dependencies:
  - AD-483
  - AD-484
references:
  - docs/decisions/process-component.md
priority: high
type: feature
ordinal: 107000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 55762320-b9ff-4b7d-9688-1e4c795eda1a
    role: created
    date: '2026-12-10'
  - agent: claude-code
    id: 0f05b27d-6b3b-4b0f-97eb-2f0e5b19d114
    role: worked
    date: '2026-12-11'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/process-component.md (Question 2 and What it obligates) ships the development process as one skill in the skills package, `delivery-loop`: an always-loaded core (a folder of rule files, one rule per file, holding commits, the checkpoint cadences and logged defaults, the review loop's obligation and the backlog, plus a named trigger for each step that has a procedure), an entry point, step references and, later, scripts. Its first slice designs the `delivery-loop` leaf under the `delivery-process` sub-HLD and moves this repo's process rules into the skill as the decision doc's appendix sorts them, so there is one copy:
- link this repo's `.claude/rules/delivery-loop` to the core in `skills/delivery-loop/`, and leave `AGENTS.md` with this repo's own rules, its cadence line and the pointer line a consumer gets at onboarding;
- add the rule link to the repo-setup LLD's skills layout and its specs (a cascade into that segment);
- bring in AD-180's stop-summary rule (AD-180 is closed with this task) and the brief-writing lessons held in AD-372's comments;
- ship the delivery checkpoint's wording as it stands before AD-185's trial; if that trial is running, this repo keeps its trial form by excluding the shipped rule file in `claudeMdExcludes` and stating the trial form in full;
- write the shipped text to stand in a rendered repo: anything it cites from this repo (the review log's row format, for one) moves into the skill, and a rule or trigger that names something a rendered repo may lack (the backlog, the task tracker, the review log) applies where the repo has it;
- add single-prompt evals for the core's step triggers, each seeding a repo at one step and checking that the agent reads the reference the trigger names;
- state the four checkpoint cadences in the skill's core (Question 2, and docs/decisions/checkpoint-cadence.md, Other repos): every phase as the default, three checkpoints, and the experiments delivery only and none with their escalation rules; the two stops that hold under every cadence; how the commit rung applies; and that a cadence other than every phase applies only where the developer names it in an instruction file the agent loads or asks the session for it. The experiments and that condition are new shipped text, not in this repo's `AGENTS.md` today. Under every phase, the leaf also sets which phase stops a review loop inspects in the developer's place: process-component.md says only "LID's own stops", while checkpoint-cadence.md describes a loop standing in at the tests stop and the completion sign-off (the delivery-process sub-HLD leaves this to the leaf). Whichever split it sets, where no developer-inspected checkpoint follows a review loop, the leaf also sets where that loop's escalation goes (the decisions require a person; widen the sub-HLD's *Escalation stop*, now defined for delivery only and none, so the *stop* record has a kind for it), where *Default*'s "the phase's checkpoint" points for a question raised in a loop-inspected phase, and where *Hand-back* falls when no final stop follows the last loop, amending those three entries in the sub-HLD. It also settles, with AD-164, whether a wave's stored triage ruling counts the reading the developer chose for a reviewer-raised fork put to them mid-loop (triage complete only after those rulings), or stands as triage wrote it, with a non-recommended reading treated as a change asked for at a stop that restarts the count, and amends the sub-HLD's restart list or triage-completion rule to match. Under every phase, the *developer ruling* record should also keep the reading or answer the session recommended, for a fork it found itself and for a question asked at a phase checkpoint, so the cadences can be judged by how often the developer departs from it; add that field to the sub-HLD's ledger contract in the same slice. The leaf also says how a developer names a cadence, which the rule file the copier-python draft renders for the `checkpoint_cadence` answer does.
Apart from adding the cadences this repo doesn't run, having a cadence asked for in the session, a stop at every phase among them, hold for the rest of the slice rather than the session, and having the repo's checks run before each review wave as well as at hand-back, it changes no rule's meaning for this repo; a rule whose meaning should change goes through its own decision. The LLD probes and the testable-design procedure stay this repo's rules while on trial.

**Why it matters:** rendered repos get none of the process today, and this repo's rules can't ship while they live only in its `AGENTS.md`.

**Why an agent:** mostly a move of existing rules through LID, plus the cadence text the decision specifies; the developer rules at the checkpoints
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 skills/delivery-loop/ holds a core folder of rule files, an entry point and step references, and the skill passes the skills package structure tests
- [x] #2 This repo loads the core through .claude/rules/delivery-loop, and AGENTS.md keeps no second copy of a moved rule
- [x] #3 Single-prompt evals show the agent reads the reference each core trigger names
- [x] #4 The stop-summary rule from AD-180 is in the shipped text
- [x] #5 The core states all four cadences with their escalation rules and the condition that a cadence other than every phase applies only where the developer names it in an instruction file the agent loads or asks the session for it
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Deferred from the intent loop's wave 1 (tmp/review-waves/delivery-loop/wave-1/triage.md): (1) when AGENTS.md is edited, add a note to each task naming a moved AGENTS.md rule (AD-163, AD-185, AD-410, AD-411, AD-416, AD-432, AD-438, AD-474; AD-372 is Done) giving the skill file that now holds it; for AD-416 say rung 1 means excluding commits.md, for AD-163 that every phase has one loop; leave commit-autonomy.md:9 as a dated record or update its citation; (2) at delivery, fill the copier-python draft load-the-delivery-loop-core-and-offer-the-checkpoint-cadence's placeholders (core folder rules/, scratch folder tmp/review-waves/, commit-message.md) and its every-phase help text from the ruled cadence, saying why an unseen default meets LID's express authorization; have that draft render docs/review-log/ (with a README pointing at the skill's references/review-log.md) for the delivery only and none answers, or have the help text say an experiment needs a review log; and correct the "stop at every LID phase" wording in the carry-the-three-checkpoint-session-cadence-to-rendered-repos draft (wave 2's X2 and X3); and have the load-the-core draft render a rule file that isn't path-scoped and names the chosen cadence, which the core defines (DLV-LOOP-CAD-002), for every answer, every phase included, so the repo's choice wins over a user-level line (replacing the draft's sentence that every phase renders no file and that `copier update` deletes it); and correct that draft's claim that the core's step triggers name the task tracker (only backlog.md does, where the repo has it; wave 4's W4-O3); (3) at hand-back, update README.md's status, its section on this repo itself and its components table for the shipped skill; (4) close AD-54 with this task, since DLV-LOOP-CORE-003 settles its collision (row 14); (5) slice 2 delivers DLV-LOOP-EVAL-001 and DLV-LOOP-EVAL-002 (docs/intent/delivery-process/delivery-loop/delivery-loop-specs.md).

Slice 1 delivered (2026-12-15): notes (1) to (3) done in the slice (notes on AD-163, -185, -410, -411, -416, -432, -438, -443, -472, -474; commit-autonomy.md's citation; both copier-python drafts; README.md). Still open: (4) close AD-54 when this task closes; (5) slice 2's trigger evals (AC #3).

Close AD-180 with this task too, as the description and AC #4 say (its stop-summary rule is in references/stops.md).

Slice 2 (trigger evals, DLV-LOOP-EVAL-001 to -007), deferred from its intent loop's wave 26 (B2) for the code phase: in evals/README.md, replace "(an interactive run, another live session, a real compaction, or the order of tool calls)" with "(an interactive run, another live session, or a real compaction)", and add after that sentence: "An `llm` grader's judge sees tool calls only in a trace's first and last 12 messages, but a `regex` grader over the trace sees their order throughout, as `evals/delivery-loop/` does." The session-wrap-up segment's matching claims are AD-510.

Slice 2 delivered (2026-12-16): six cases in evals/delivery-loop/ (DLV-LOOP-EVAL-001 to -008; -002 to -008 verified by structure tests and marked [x]). The developer ran each case once on 2026-12-16 (review log Evals 1 and 2: seven runs, all passing; a kept trace confirmed the order pattern's tool-call shape on Claude Code 2.1.351), then asked at delivery for NotebookEdit in each case's disallowed_tools, --ablation none in the run command and Decisions row 21 restated. The full run on 2026-12-17 (review log Evals 3 and 4) failed trigger-stops and trigger-review-log in most runs because the appended core named no path to the skill; at the held delivery checkpoint the developer ruled that each core file in the cases gets a header naming its path and each scaffold links the plugin's skill as `.claude/skills/delivery-loop` with `.claude/rules/delivery-loop` into it (DLV-LOOP-EVAL-003, -009), and filed the skill-side fix as AD-518. A check run (Evals 5) then failed 4 of 5 because Glob doesn't look inside the linked skill folder, and the developer ruled that each scaffold copies the skill there instead (`cp -rL`; DLV-LOOP-EVAL-009). With the copy, trigger-stops passed 5 of 5 (Evals 6), and the full run of the suite passed 18 of 18 (Evals 7), so AC #3 and DLV-LOOP-EVAL-001 are done.
- Eval fixtures (wave 33 C1, deferred): done in wave 34, with the changes asked for at delivery: the review-loop and briefs records count EX-7's task among the changed files, and the briefs and review-log scaffolds' wave-1 snapshots copy it.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 55762320-b9ff-4b7d-9688-1e4c795eda1a
created: 2026-12-11T03:40:53Z

---

Four more brief-writing lessons, from AD-372's slice 2 review loop (2026-12-10), for the step references with the ones held on AD-372:
- For a change that records a ruling which replaces or renames components, grep for every superseded name (here "review-wave orchestration", "spec-review loop", "lens files (AD-175)"), not only the grep the decision names, and for tasks filed after the decision that cite its task ID. The decision's own grep missed docs/process-lessons.md, the LLD probes' open question and AD-478.
- Tell triage to check that a suggested fix solves the reported problem, not only that the claim holds: one reviewer's fix (an outbox blocker on AD-488) would have cleared long before the condition it guarded.
- When a reviewer lists items it considered and didn't report, carry them into the next wave's brief with the ruling or decision-log row that covers them, so they aren't weighed again.
- For a large doc with one-line paragraphs (the HLD), tell the reviewer to pipe the word-diff through the change-extraction grep from the start and then read the doc whole for context; and to exclude __pycache__ from recursive greps over skills/, where .pyc files match as noise.

---

author: claude-code 90290d8e-7ecc-48d8-aec1-e8c2cd276ba1
created: 2026-12-11T04:03:20Z

---

AD-484 found that Claude Code 2.1.345 skips a dangling rule link silently in a local session, and loads a rule through the link with no approval once the target exists, gitignored or not (docs/decisions/process-component.md, Evidence, Claude Code 2.1.345). The delivery-loop leaf design records that result with the version it was seen on, as AD-484 asked.

---

author: claude-code 90290d8e-7ecc-48d8-aec1-e8c2cd276ba1
created: 2026-12-11T04:24:14Z

---

Two more brief-writing lessons, from AD-484's review loop (2026-12-10), for the step references:
- Tell reviewers who compare wave snapshots that `git diff --no-index` exits 1 when the files differ, so a comparison that printed its diffs isn't a failed command.
- Have a triage brief quote the bar in docs/decisions/review-wave-stopping.md (accept no "wording tweaks or trivial smells that aren't worth a wave") along with the definition of accepted, which on its own only says a finding is accepted when triage sorts it fix now.

---

author: 7020dbaf-2b35-4fc4-b9af-b39540d584db
created: 2026-12-11T12:19:27Z

---

Five more brief-writing lessons, from AD-483's review loop (2026-12-10), for the step references with those above:
- A brief for a change that defines a contract between components names the tasks that read the contract, and the rules outside the change that already settle cases (the review log README's column rules, AGENTS.md's Checkpoints and Review waves rules), so the reviewer checks them before reporting a gap: two contract findings came from the README's Found and Phase rules, and one claimed harm fell apart against AGENTS.md.
- After a fix widens or renames a defined term, the next wave's brief asks reviewers to check every passage, in the doc and in the decisions it cites, that used the narrower term: widening "checkpoint" to "stop" in wave 1 caused two wave-2 findings.
- Tell triage that a gap which arises only under a detail the design leaves to a leaf can be deferred onto that leaf's task rather than fixed in the design: that hint decided two wave-5 rulings.
- Before drafting a design from decisions, check that the decisions agree on every mode the design covers, and take a disagreement to the developer at intake: the two decisions describe the every-phase cadence differently, and it produced forks in four waves.
- For a short doc, reviewers found the previous wave's fixes note plus a whole-doc read enough to find the batch, and skipped the snapshot diff. A brief that asks reviewers to check LID's walk points to the installed skill's SKILL.md, since the repo has no docs/lid/workflow.md.

---

author: claude-code 90290d8e-7ecc-48d8-aec1-e8c2cd276ba1
created: 2026-12-11T14:01:58Z

---

AD-485 confirmed AD-492's local results in a single-repository cloud container on Claude Code 2.1.345: the core loads from disk once the SessionStart hook installs its target (first prompt, /clear, compaction), so the hook's print is a second copy, and one atomic exchange keeps the target readable during a reinstall. The project-thread question is recorded as not testable. docs/decisions/process-component.md, Open question 2 and Evidence. A resumed session wasn't tested. The leaf records these with the version and sets the print's session sources from them.

---

author: claude-code 90290d8e-7ecc-48d8-aec1-e8c2cd276ba1
created: 2026-12-11T20:58:14Z

---

Three more brief-writing lessons, from the AD-492 and AD-485 review loops (2026-12-11), for the step references:
- Have triage that writes replacement text grep for every restatement of the requirement it changes, and check each fact in its text against the evidence. In AD-492, wave 2's fix text brought back an overstatement wave 1 had removed and missed one restatement, which cost two more waves.
- In a reviewer brief, quote the text each earlier accepted finding fixed, not only its ID, so a later fix that brings it back in new words is caught.
- When two uncommitted slices are stacked in one worktree, snapshot the lower slice's reviewed state as a baseline, and have the upper slice's reviewers diff against it to find their batch.

---

author: cc1fc8c8-2334-4a49-9d67-52b351f46104
created: 2026-12-12T03:22:00Z

---

Brief-writing lessons from AD-438's slice (2026-12-08 to 11), for the step references. AGENTS.md's Review waves rule now carries the short form, in step 1 (the fixes note names the sections and table rows each fix added or rewrote) and step 4 (carry each fix to every other place that restates the changed fact, the decision log and any working record the next wave's brief points to included; not the snapshots, triage files or review-log rows). Moved here from AD-372:
- The places a fix must reach include the session's decision log and the need record the reviewers read: in AD-336's note wave 2 escalated on fix-caused findings, a decision-log row had gone stale and the need record lacked a requirement the developer added mid-search (docs/review-log/2026-12-06-prior-art-external-tracker-blockers.md).
- Naming in the fixes note the rows and sections a fix added or rewrote lets the next wave's brief point reviewers at the batch to check (step 2), and gives the author the list of changed facts to sweep for restatements (step 4), without grepping each snapshot line by line.
- In a long note, a candidate's standing restated across sections (shortlist, candidates table, matrix, classes, gaps, comparison, scenario walk) is where several fixes missed a copy (AD-371 waves 1-3); the prior-art skill now carries a check before saving for that, but a wave's fixes need the same sweep.

From AD-438's own intent loop:
- Say in each reviewer brief whether it is the intent loop or the delivery loop, so tests that fail on purpose before the tests phase aren't reported as findings.
- After a wave's fixes, grep each fix's key phrase across the skill, every one of its references, the LLD and the specs, and check the sibling rule beside each fixed one (Sizes beside Routes, say). In AD-438, waves 2, 3 and 4 each accepted a restatement the previous wave's fix had missed. This extends the AD-492 lesson above from triage's replacement text to the author's own fixes.
- Don't ask triage to tag findings fix-caused: the trigger and the review-log column were retired on 2026-12-07 (AD-393).
- An open question for the step reference: how triage applies "worth another wave on its own" to a one-phrase fix when other accepted findings mean a wave runs anyway. Two triage agents in AD-438 judged each such finding alone, and rejected fixes that would have cost nothing extra.
- A blind divergence reader's spec extract should carry the specs its lines cite and the terms they use; an extract without them produced forks that the cited specs already settled.

---

author: 2d6327dd-2f79-4f40-8a69-76ad6909a56c
created: 2026-12-14T13:34:12Z

---

Brief-writing lessons from AD-438's delivery loop (2026-12-14), for the step references:
- A reviewer brief's list of places where a fix may be restated should include task comments, not only task descriptions. Wave 2's only finding came from a comment on AD-424 that named which graders a later port must update, and the brief's list hadn't pointed there.
- A delivery-loop brief should say that the author marks implemented specs `[x]` at the delivery checkpoint, so reviewers don't report them as unmarked (wave 1 raised it, and triage rejected it).
- A brief that lets reviewers run a fixture's scaffold should name a scratch directory outside the wave folders, which are the snapshot record.
- A slice that runs two loops on one component (intent, then delivery) has no place in today's snapshot rule for the second loop's folders. AD-438 moved the intent loop's folders to `intent-loop/wave-<n>/` and numbered the delivery loop's from 1, matching the review log's per-loop *Wave* count. The leaf's "wave folder numbers run on across the component's slices" should say how a slice's second loop numbers its folders, consistently with the review log's *Wave* column.

---

author: 0f05b27d-6b3b-4b0f-97eb-2f0e5b19d114
created: 2026-12-12T04:10:18Z

---

Brief and triage lessons from slice 1's intent loop (2026-12-11, waves 1–10), for references/briefs.md and references/review-loop.md:
- Check any triage claim that a spec "covers" something against the spec's wording: two such claims were false (REPO-005 for held brief lessons; an AD-421 note claiming commits.md covered the ledger commit).
- Triage gives exact wording for each accepted fix, and the next wave's brief asks reviewers to compare the applied text with it: three fixes were applied incompletely and were found that way.
- Triage says whether the batch changes what a session does, so whether the LLD probes run isn't left to the author; a skipped edge-case run let a resume gap through to the next wave.
- When a fix adds a case to a spec, recheck any earlier "no edit needed" claim against that case.
- Every probe ruling that chooses between readings gets a decision-log row; check a probe's Rulings section against the log (two forks lacked rows).
- After moving content between files, grep task bodies and docs for the old file name, anchored so it doesn't match look-alikes (`rules/cadence\.md`, not `cadence.md`, which matches checkpoint-cadence.md).
- Name in the brief the repo-specific facts a lens depends on, such as CLAUDE.md being a symlink to AGENTS.md: a wave-10 finding turned on it.
- For complete spec-citation lists use `command grep -rln -e '<ID prefix>' backlog docs`: a recursive pipeline with several -e patterns and a grep -v filter missed citing tasks.
- Compare wave snapshots with absolute paths (relative ones fail under `git -C`) and skip unchanged files with `cmp -s` first; read one-line-paragraph docs with Read, since `sed | cut -c` truncates them.
- When a brief is copied from the previous wave, update every wave number in it.
- Line numbers cited into decision docs drift between snapshots; check them before quoting.

---

author: cd59cdcb-ef85-4306-b50a-8e94b2c67d88
created: 2026-12-16T03:27:13Z

---

Brief and triage lessons from slice 1's intent loop after the rework (2026-12-11 to 2026-12-15, waves 11–18, probes edge-case-9 to -13 and decision-coverage-11 to -17), for references/briefs.md and references/review-loop.md:
- Triage and probe rulings on prose instructions (design docs, specs, skill text): accept a gap only when an agent would go wrong in common use, or when two passages contradict; reject a rare case whose fix would add a rule. Without this bar the probes kept raising rare-path findings, and the design grew a rule for each until the developer ruled rework at wave 10's escalation.
- Word a ruling's fix to the case its reasoning covers: edge-case-10 F2 reasoned from the intent checkpoint but was worded for every earlier stop, which contradicted LID's approval rule under every phase (wave 15, decision row 88).
- When a fix adds an obligation, grep for claims it makes false (such as "changes no rule's meaning"), not only for copies of the wording it replaced: three wave-15 reviewers found the contradiction only that way.
- Triage counts Found after merging duplicates, as the review-log README defines it: a count taken before merging put a wrong Found in a review-log row.
- Tell reviewers that the change-extraction grep drops deleted lines that contain brackets (such as a `[ ]` spec marker), so they check spec deletions with plain `git diff`.
- Tell reviewers that retired-ID hits in dated review-log rows are records, not findings. Give arrow reviewers two cheap checks:
  - Accepted + Deferred + Rejected = Found on each review-log row (awk);
  - cited against defined spec IDs (two sorted lists and `comm -23`).
- Where one spec moves a whole rule set into the skill (REPO-005), say in the brief that it covers omissions from specs that list a file's contents, so reviewers don't report each omission.
- Tell triage to read each review file separately, and to read large docs with Read and allow_large: a combined `cat` overflows the output limit.

Build note for the delivery phase: write the every-phase cadence's name so it can't be read as "in each phase". Reviewers and probes misread "under every phase" twice.

---

author: 9b745ed2-f99b-4caa-b066-3b4d75ba4f0a
created: 2026-12-17T01:14:15Z

---

Brief and triage lessons from slice 1's delivery loop (2026-12-15 to 16, waves 19–24, before and after the rebase onto main), for references/briefs.md and references/review-loop.md:
- State check results with the run they came from (log path, and the tree state it ran against), and rerun the checks after the last edit before briefing: wave 19's brief said `mise run check` passed, but spec markers set after that run failed lidc's coverage check.
- Save each lens brief and the triage brief in the wave folder beside brief-common.md: reviewers couldn't check whether a wave's briefs asked for what review-loop.md requires (the README check), since those briefs existed only in dispatch prompts.
- When the slice is already committed (after a rebase), name the old base for main's changes: `git diff <commit>~1` shows only the slice's own diff, and a reviewer had to find main's changes through the reflog.
- Exclude `.venv/` and eval scaffolds (`evals/*/scaffold.sh`, which hold deliberate injected text) from recursive greps; skip non-regular files before `cmp -s`; inside `xargs` use `/usr/bin/grep`, since `command` is a shell builtin.
- A decision row's cascade list can miss restatements main added since the branch point: grep the fact's wording across the docs before closing the cascade (wave 22 found the HLD's Components row still describing the cloud print).
- Tell triage that decision records and closed-task summaries own their facts: "carry each fix to every restatement" doesn't pull them in (wave 22, C22-2).
- Point reviewers at earlier waves' "considered and not reported" lists: most of a late wave's effort went into re-checking items already weighed.

---

author: 2f6e6c13-f3dd-4a31-a292-08afbdf2aeac
created: 2026-12-17T14:11:46Z

---

Brief and triage lessons from slice 2's loops (2026-12-16 to 17, waves 25–38), for references/briefs.md and references/review-loop.md:
- Snapshot diffs: loop with `find -print0`, skip the wave folder's own brief, lens, review and triage files, give each wave and lens its own scratch folder, and use absolute paths for every redirect; reviewers lost time to all four.
- A brief copied from the last wave must drop superseded state lines: a stale "nobody has run them yet" contradicted a later paragraph.
- Give reviewers the facts from kept traces and a line keeping file reads inside the repo: a reviewer looking for traces ran `find /`.
- Check applied fixes against every numbered item of the triage that set them, not only the fixes note: wave 36's fix was applied in part, which only wave 37's item-by-item check caught.
- After a fix that edits fixture scripts, run them: an edit joined `EOF` to the line before it and broke five scaffolds while the checks stayed green.

---

author: 2f6e6c13-f3dd-4a31-a292-08afbdf2aeac
created: 2026-12-17T14:11:47Z

---

Slice 2 stopped at the context limit (2026-12-17). The trigger cases still fail (review log 2026-12-17, Evals 5: trigger-stops 4 of 5) because Claude Code's Glob doesn't follow the seeded `.claude/skills/delivery-loop` link. Open fork for the developer: copy the skill into the seeded repo (`cp -rL`) instead of linking it, which reverses decision row 16 and changes DLV-LOOP-EVAL-009 and its test. Rows 16 and 17 still wait on the developer's ruling. The slice's decision log is tmp/review-waves/delivery-loop/decisions.md in the AD-486-slice-2 worktree.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Built the delivery-loop skill (skills/delivery-loop/) from this repo's process rules. Slice 1 (2026-12-15): an always-loaded core of five rule files in rules/ (commits, cadence, review loops, backlog, step triggers), loaded here through .claude/rules/delivery-loop, with SKILL.md and six step references; AGENTS.md keeps only this repo's own rules; AD-180's stop-summary rule is in references/stops.md. Slice 2 (2026-12-17): six single-prompt eval cases in evals/delivery-loop/, one per step trigger, each checking that the agent reads the step's reference before doing the step (DLV-LOOP-EVAL-001 to -009). Verified by the skills package and delivery-loop structure tests (mise run check) and by the full eval run, 18 of 18 passing (docs/review-log/2026-12-17-delivery-loop.md, Evals 7). Risks: triggers name no path to the references, so an agent with the core but no path can miss them (AD-518); the cases model a repo that installs the skill as a copy, and runs in a repo that only links it weren't tested.
<!-- SECTION:FINAL_SUMMARY:END -->
