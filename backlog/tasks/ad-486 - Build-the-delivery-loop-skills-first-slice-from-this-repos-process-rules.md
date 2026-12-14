---
id: AD-486
title: Build the delivery-loop skill's first slice from this repo's process rules
status: To Do
assignee: []
created_date: '2026-12-10T13:11:39Z'
updated_date: '2026-12-14T13:34:12Z'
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
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/decisions/process-component.md (Question 2 and What it obligates) ships the development process as one skill in the skills package, `delivery-loop`: an always-loaded core (a folder of rule files, one rule per file, holding commits, the checkpoint cadences and logged defaults, the review loop's obligation and the backlog, plus a named trigger for each step that has a procedure), an entry point, step references and, later, scripts. Its first slice designs the `delivery-loop` leaf under the `delivery-process` sub-HLD and moves this repo's process rules into the skill as the decision doc's appendix sorts them, so there is one copy:
- link this repo's `.claude/rules/delivery-loop` to the core in `skills/delivery-loop/`, and leave `AGENTS.md` with this repo's own rules, the cadence's authorization line and the pointer line a consumer gets at onboarding;
- add the rule link to the repo-setup LLD's skills layout and its specs (a cascade into that segment);
- bring in AD-180's stop-summary rule (AD-180 is closed with this task) and the brief-writing lessons held in AD-372's comments;
- ship the delivery checkpoint's wording as it stands before AD-185's trial; if that trial is running, this repo keeps its trial form by excluding the shipped rule file in `claudeMdExcludes` and stating the trial form in full;
- write the shipped text to stand in a rendered repo: anything it cites from this repo (the review log's row format, for one) moves into the skill, and a rule or trigger that names something a rendered repo may lack (the backlog, the task tracker, the review log) applies where the repo has it;
- add single-prompt evals for the core's step triggers, each seeding a repo at one step and checking that the agent reads the reference the trigger names;
- state the four checkpoint cadences in the core (Question 2, and docs/decisions/checkpoint-cadence.md, Other repos): every phase as the default, three checkpoints, and the experiments delivery only and none with their escalation rules; the two stops that hold under every cadence; how the commit rung applies; and that a cadence other than every phase applies only where an instruction file the repo loads records its developer's choice and says it governs over LID's stop at every phase. The experiments and that condition are new shipped text, not in this repo's `AGENTS.md` today. Under every phase, the leaf also sets which phase stops a review loop inspects in the developer's place: process-component.md says only "LID's own stops", while checkpoint-cadence.md describes a loop standing in at the tests stop and the completion sign-off (the delivery-process sub-HLD leaves this to the leaf). Whichever split it sets, where no developer-inspected checkpoint follows a review loop, the leaf also sets where that loop's escalation goes (the decisions require a person; widen the sub-HLD's *Escalation stop*, now defined for delivery only and none, so the *stop* record has a kind for it), where *Default*'s "the phase's checkpoint" points for a question raised in a loop-inspected phase, and where *Hand-back* falls when no final stop follows the last loop, amending those three entries in the sub-HLD. It also settles, with AD-164, whether a wave's stored triage ruling counts the reading the developer chose for a reviewer-raised fork put to them mid-loop (triage complete only after those rulings), or stands as triage wrote it, with a non-recommended reading treated as a change asked for at a stop that restarts the count, and amends the sub-HLD's restart list or triage-completion rule to match. Under every phase, the *developer ruling* record should also keep the reading or answer the session recommended, for a fork it found itself and for a question asked at a phase checkpoint, so the cadences can be judged by how often the developer departs from it; add that field to the sub-HLD's ledger contract in the same slice. The leaf also defines the form of the cadence record that a rendered repo's `checkpoint_cadence` rule file carries, which the copier-python draft renders.
Apart from adding the cadences this repo doesn't run, it changes no rule's meaning for this repo; a rule whose meaning should change goes through its own decision. The LLD probes and the testable-design procedure stay this repo's rules while on trial.

**Why it matters:** rendered repos get none of the process today, and this repo's rules can't ship while they live only in its `AGENTS.md`.

**Why an agent:** mostly a move of existing rules through LID, plus the cadence text the decision specifies; the developer rules at the checkpoints
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 skills/delivery-loop/ holds a core folder of rule files, an entry point and step references, and the skill passes the skills package structure tests
- [ ] #2 This repo loads the core through .claude/rules/delivery-loop, and AGENTS.md keeps no second copy of a moved rule
- [ ] #3 Single-prompt evals show the agent reads the reference each core trigger names
- [ ] #4 The stop-summary rule from AD-180 is in the shipped text
- [ ] #5 The core states all four cadences with their escalation rules and the condition that a cadence other than every phase applies only where the repo records its developer's choice, and the leaf defines the form of that record
<!-- AC:END -->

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
<!-- COMMENTS:END -->
