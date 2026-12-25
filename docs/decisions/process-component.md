---
node: high-level-design
---

# Decision: The process component's boundary and how its guidance reaches repos

**Status:** accepted. The developer ruled on each question (task AD-372). Each question's Selection records the ruling, and the HLD records it in turn.

## Context

The development process this repo runs is LID's walk, three checkpoints per slice, review loops with separate triage, the review log, commits drafted for the developer, and the backlog. Today it is mostly prose in this repo's `AGENTS.md` working rules, backed by decision docs ([review waves](review-wave-stopping.md), [checkpoints](checkpoint-cadence.md), [enforcement](enforcement-model.md), [test first](test-first.md), [commit autonomy](commit-autonomy.md)) and by skills: LID's, plus the task tracker, prior-art search and session wrap-up from the skills package. None of the working rules reach a repo rendered from a template. copier-python renders no instruction file, because LID's `/update-lid` writes the repo's own `AGENTS.md` block. A rendered repo gets LID's skills and the prior-art search, with the task tracker, session wrap-up and a starting backlog waiting on copier-python outbox drafts, and none of the process around them.

The HLD plans the rest of the process as separate components: review-wave orchestration with a commit gate, a spec-review loop around LID's design phases, and process hooks. It says process guidance ships as skills. The [process synthesis](../prior-art/2026-11-10-agentic-development-process-synthesis.md) treats these as one process whose parts feed each other: triage routes findings back up the arrow, the review ledger feeds the stop check, the merge gate and the overhead reports, and the checkpoint cadence depends on review loops standing in for the developer at each LID phase. Building each as its own component would spread one data model (the slice, the wave, the finding, the ruling) across several designs.

[The shared-guidance prior-art note](../prior-art/2026-12-06-shared-guidance-delivery.md) searched for how process guidance written once can reach many repos and be used by default. It recommended a blend: copier renders a committed rule file for Claude Code, its text authored in the skills package and synced into each template by a custom step. It left open how far tenet 9 holds, what goes in the always-loaded file, and two unverified facts about APM and copier. Those facts were checked for this decision ([Evidence checked for this decision](#evidence-checked-for-this-decision)).

Four findings from earlier work bear on every question below:
- **Prose doctrine doesn't enforce; specific rules at the point of failure can.** General prose rules showed no effect over control, while one specific, mandatory rule did, and coaching text attached to a lint finding raised genuine fixes sharply ([synthesis principle 1](../prior-art/2026-11-10-agentic-development-process-synthesis.md#cross-cutting-design-principles)). Code should do the mechanics and agents the judgment (principle 9).
- **Rules that load by themselves are used; skills an agent must choose to load often aren't.** Always-loaded instructions cost inference, but the studies found no effect of their length (the shared-guidance note, Papers).
- **Lessons belong at the step that needs them.** Sessions here keep adding corner-case rules to `AGENTS.md` that only one step needs: ten lessons about writing review and triage briefs are held on task AD-372 instead, waiting for a place that loads at that step.
- **One copy.** This repo must run on the same guidance it ships, not on a second copy kept in step by hand (the developer's requirement for this decision).

## Decision Elements

- **Followed by default** (major). In every session where the process can run, the rules that must always hold are in context without the agent choosing to load anything, and each step's procedure is loaded at that step.
- **One source** (major). The guidance is written once, in one repo, and every repo that uses it, this one included, gets it from there by version.
- **No hand edits per release** (major). A guidance release reaches consumers through the existing automated update path (HLD Goals), and templates stay declarative (HLD, "Templates are declarative").
- **Degrades gracefully without custom hooks** (major). Some environments forbid a repo's own hooks. There the core loads, each step's procedure is reachable, and every step and every check of its result runs without a hook, at hand-back and in CI. What only a hook can supply is stated as unavailable there: gate state the agent can't write (so gates check state the agent could have written), and a commit seal recorded from the developer's own prompt (so such a repo stays at commit rung 0). Session types that run no hooks are cloud sessions, covered by the next element.
- **Cloud sessions as far as practical** (moderate). Cloud sessions are supported where that costs little. They already have other limits, such as no access to other repositories and no custom sandbox, so a gap there is stated rather than designed around.
- **Small always-loaded core** (moderate). What every session carries is the few rules that apply at many points; the rest loads at its step.
- **Mechanics in code** (moderate). Steps a script can do or check (snapshots, wave counts, log rows) are done by scripts, not restated as prose.
- **Coexistence** (moderate). Each repo keeps its own instructions, including LID's block, and shared updates never edit them.
- **Build cost** (moderate). Custom pieces are small, and run once per template repo rather than in every consumer.
- **Other agents** (minor). Agents other than Claude Code can find the guidance (tenet 8: portable by default, Claude Code features where they pay).

## Question 1: How the process is designed

### Separate components, as the HLD plans now

Review-wave orchestration, the spec-review loop and process hooks each get their own leaf LLD under the HLD, with the ledger inside review-wave orchestration. The data the parts share is specified in whichever component writes it first, and the others cite it across segments.
- **Fits the process's coupling: weak.** The ledger's records are read by the stop check, triage, the merge gate and the overhead reports, so most changes to them cascade across segments, and LID pauses at each segment boundary.
- **Build cost: strong now.** Nothing to restructure.

### One leaf LLD for the whole process

A single design doc and specs file for everything.
- **Fits the coupling: strong**, since there are no internal segment boundaries.
- **Size: weak.** Guidance text, ledger records, stop check, dispatch, lenses, triage, gates, hooks and test-evidence checks would make one segment with a few hundred specs, too large for one probe or review to read whole.

### A process sub-HLD with leaf LLDs per mechanism

`docs/intent/delivery-process/` holds a sub-HLD named `delivery-process` (HLD-shaped, owning no specs) that defines the shared vocabulary (slice, checkpoint, wave, finding, ruling, fork), the flow between steps, and the ledger record as the contract its children read and write. Each mechanism is a leaf beneath it, designed when it is built:

| Leaf | Owns | Tasks it takes |
|---|---|---|
| `delivery-loop` | The shipped skill of the same name: its always-loaded core, its entry point, the procedure for each step, and how the guidance reaches repos, this one included | AD-180, AD-239, the interim rules AD-199 wrote, the copier-python outbox draft on the checkpoint cadence |
| review ledger | Ledger records, the generated review log, the stop and escalation check, overhead reports | AD-163, AD-164, AD-415 |
| review orchestration | Lenses, the dispatch plan, the verdict format, triage, routing findings up the arrow; its document mode is the spec review around LID's design phases | AD-175, AD-176, AD-177, AD-178, AD-214 |
| gates and hooks | The sandbox baseline for gate state, the hooks that record state into it, the advisory earned-stop hook, the commit and pull-request gates, the autonomy-rung policy and sealed commit messages, and how hooks reach consumers | AD-152, AD-160, AD-165, AD-188, AD-191, AD-192, AD-193, AD-215 |
| test evidence | The checks that added tests fail on the base tree and that the green survives a source-only re-run | AD-181, AD-181.1, AD-182, AD-183 |

A process rule on trial stays this repo's rule until its trial keeps it, and only then moves into the `delivery-loop` skill, by its own decision. Two are on trial now: the LLD probes, and the testable-design procedure that AD-185 writes, with AD-184's prompt builder for its roles. Their tasks keep their scope and get no edge to the sub-HLD. While a trial changes a shipped rule, such as AD-185's wording for the delivery checkpoint, this repo overrides it the way a consumer would (Question 5): it excludes that rule file in its own `claudeMdExcludes` and states the rule's trial form in full in its own instructions. Trials, evals and rulings that bear on a leaf without building it (AD-166, AD-168, AD-186, AD-187, AD-200, AD-201, AD-221, AD-225, AD-404, AD-416) keep their scope, and the leaf reads them when it is designed.

Existing segments stay where they are and are cited by the sub-HLD: the task tracker, session wrap-up and its subagent notes hooks, and the LLD probes. The probes are meant to ship: once their trial shows they work well, their prompts and the rule that runs them move into the `delivery-loop` skill.
- **Fits the coupling: strong.** The shared contract has one home above the leaves; a change inside one mechanism cascades freely within its leaf.
- **Size: strong.** Each leaf is one mechanism, sized like the existing segments.
- **Build cost: moderate.** One sub-HLD to write before the first leaf. The test-evidence checks and the rung policy, ready today, pause until it is written. AD-239, also ready, waits for the `delivery-loop` leaf's first slice, and the hook-delivery ruling AD-152 waits for AD-215. Leaves for unbuilt mechanisms are not written until they are built.

### Selection

**A process sub-HLD with leaf LLDs per mechanism.** It is the only option that gives the shared data one home without making one oversized segment. The spec-review loop becomes the review orchestrator's document mode rather than a component of its own, since the synthesis plans spec review as part of the orchestrator (stage 4) and the checkpoint cadence already runs one review loop over the HLD, LLD and specs together. Process hooks become the gates-and-hooks leaf; the mechanism that carries hooks into consumer repos stays that leaf's to design (AD-215), within the constraint in Question 2.

## Question 2: What ships

### A skill per step

One skill each for review waves, triage, checkpoints, spec review and so on, plus pointers in the always-loaded file.
- **Followed by default: weak.** Each skill must be chosen at its step, and optional skills are often not loaded; the pointers would need to name every step.
- **Self-contained skills (tenet 7): weak.** The steps share the ledger, the decision log and the briefs' conventions, so each skill would depend on the others or restate them.

### Everything in one always-loaded file

This repo's working rules today, shipped as one rule file.
- **Followed by default: strong** for what is in it.
- **Small core: weak.** Every session carries every step's detail, the review-brief lessons included, and the file keeps growing with corner cases that one step needs.
- **Mechanics in code: weak.** No home for the scripts the mechanics need.

### One process skill with an always-loaded core

The skills package gains one skill, `delivery-loop`, named like the leaf that specifies it. Its name is specific, since a consumer can't give its own skill a template skill's name. It holds:
- **an always-loaded core**, a short folder of rule files, one rule per file, holding the rules that apply at many points or must hold even if the skill is never opened: commits drafted for the developer, that every slice clears a review loop before its commit, that outstanding work goes in the backlog, the checkpoint cadence (below), and a named trigger for each step that has a procedure ("before writing a review brief, read the `delivery-loop` skill's `references/review-briefs.md`"). Each trigger is a directive at a named step, the one form of pointer the evidence supports;
- **an entry point** (`SKILL.md`) that walks a slice through LID with the checkpoints, and routes to the step references;
- **step references**: the review-wave procedure, reviewer and triage briefs with the held lessons, the review log's rules, fork handling, hand-back checks;
- **scripts** for the mechanics as they are built (snapshots, the ledger, the stop check, the dispatch plan);
- its hooks in the plugin's `hooks/hooks.json`, as the HLD already places skill hooks. How they reach consumers is the gates-and-hooks leaf's to decide (AD-215). Whatever it decides, the process degrades gracefully where an environment forbids a repo's own hooks. A check a hook would run at the moment of the step also runs as a mise task at hand-back and in CI, and a gate falls back to the step's results (the enforcement decision's checks of the result). Two pieces only a hook can supply are stated as unavailable there: protected gate state, and sealed commit messages, so such a repo stays at commit rung 0. In a project's cloud threads and multi-repository sessions, which run no repo hooks, the hookless path holds as far as practical, and the core's absence there is a stated gap (Question 3).

The skill builds on LID's skill rather than replacing it: LID owns the arrow and its phases, and this skill owns the cadence, review loops and records around them. LID keeps a stop at every phase unless the user has expressly authorized a consolidated cadence, and only the developer can give that. So the core holds the cadences once. Each applies where the developer names it in an instruction file Claude Code loads, the repo's own or their user-level file, or asks the session for it; naming or asking for a cadence the core defines is the authorization ([`delivery-loop` leaf](../intent/delivery-process/delivery-loop/delivery-loop-design.md#choosing-a-cadence)). In a rendered repo that file is the rule file the `checkpoint_cadence` answer renders; in this repo, a line in `AGENTS.md`. Otherwise the every-phase cadence applies. The cadences:
- **every phase:** LID's stop at each design phase, with a review loop standing in for the developer at the tests stop and the completion sign-off and a delivery checkpoint after it, as [the checkpoint decision](checkpoint-cadence.md) describes LID's default; and the default;
- **three checkpoints:** intake, intent and delivery, as this repo runs them ([the checkpoint decision](checkpoint-cadence.md));
- **delivery only,** an experiment: no intake questions and no intent checkpoint. The session takes its recommended answer to every question it would have asked that has a defensible default, logs it, and stops once, at delivery, with the slice's whole decision log;
- **none,** an experiment: no stop for the developer. Review loops and triage stand in at every phase, defaults are logged, and the slice ends at its last review loop's stop with its review-log rows written, its *Checkpoint* row among them, and its commit message drafted. A repo that runs either experiment keeps a review log, so the runs leave records to judge.

Under every cadence, two things still stop the session at once: a hard-to-undo action, or one that reaches outside the repo, and a question with no defensible default that the work can't go on without. They are not checkpoints, so the experiments keep them. The commit follows the repo's commit rung ([the commit-autonomy decision](commit-autonomy.md)): at rung 0 the developer commits, so under "none" the drafted message waits for them without holding the session. A review loop that escalates at its wave limit goes to the checkpoint that follows it. Under "delivery only", the escalation of a loop that runs before tests and code is a stop of its own that leads with the escalation. Once the developer rules patch or rework and the resumed loop stops, the session goes on without stopping again. A later loop's escalation goes to the delivery checkpoint. Under "none" the session rules patch on a loop's first escalation in a slice and logs it, and a second escalation in the same slice stops the session, since a loop that twice fails to converge needs a person. The two experiments are for greenfield repos, where the aim is to see how fast and how well agents build with this process; repos that matter more keep a cadence with checkpoints until the experiments' records say otherwise. Each delivery's *Checkpoint* row in the review log names the cadence it ran under, so the cadences can be compared; AD-403 judges the three-checkpoint cadence.

In a rendered repo the choice is a copier question, `checkpoint_cadence`, with those four answers. The help text states each answer's mechanism and the risk LID warns about. Phase outputs the developer would have inspected at each boundary go ahead on review loops and logged defaults, and skipped stops are where LID says its workflow most often degrades into a rush. The two experiments are labelled as experiments. LID lets two kinds of judgment go only when told about that kind specifically, so the help text also names them. Under any cadence but every phase, a spec fork is settled by the recommended reading and logged; after the intent checkpoint, or where there is none, the spec is updated and the affected tests named. A hard-to-undo action, or a question with no defensible default that the work can't go on without, still stops the session. An answer given at the prompt, the preselected default included, is then a warned choice made with both kinds named. A render or update that never shows the question (copier's `--defaults`, or an update with `--skip-answered --defaults` in a repo that has no answer) gives no warned answer; while the default is every phase, that is the cadence with the most stops.

The answer is recorded in the repo's copier answers file, the standard record of a choice made with the template. For every answer, every phase included, the template renders a small template-owned rule file under `.claude/rules/`, so the repo's choice wins over a cadence a developer's user-level file names. It names the chosen cadence, which the core defines, and, for any answer but every phase, that spec forks are settled as defaults. The file is committed, so it loads wherever the repo's rules load, a project's cloud threads included. When the answer changes, `copier update` re-renders the file (Evidence, copier). The default is every phase while the three-checkpoint cadence is on trial here. A question added in a template update takes its default in existing repos, so the cadence with the most stops is the safe default. Once AD-403 keeps the three-checkpoint cadence, a later release can change the default for new repos, and existing answers stay as they are. This repo, which isn't a template consumer, runs three checkpoints and keeps that choice as one line in its `AGENTS.md` (which its `CLAUDE.md` is a symlink to): a fact about this repo, not a copy of the rule.
- **Followed by default: strong** for the core, **partial** for step procedures, which load through named triggers.
- **Small core: strong.** The core is a page; the rest loads at its step.
- **Mechanics in code: strong.** The skill carries its scripts (tenet 7).
- **Build cost: moderate.** The first version is a move of this repo's existing rules, not new text.

### Selection

**One process skill with an always-loaded core.** It gives the rules that must always hold the reliability of an always-loaded file, keeps the step lessons out of every session's context, and gives the mechanics a home. The sorting of today's rules into core, step references, scripts and this repo's own rules is in the [appendix](#appendix-where-todays-working-rules-go).

## Question 3: How the guidance reaches repos

Every option but the last puts the core under `.claude/rules/`, where Claude Code loads it by default, and leaves the repo's own `CLAUDE.md` and `AGENTS.md` alone. Where the core is authored in the skills package, this repo, which isn't a template consumer, links its own `.claude/rules/` entry to the source in its `skills/`, so it runs on the same file it ships.

Where each option reaches, in the session types the HLD serves (Evidence, Claude Code):

| Session | Repo hooks run | Committed `.claude/rules/` loads | Template skills present |
|---|---|---|---|
| Local, after `setup` | yes | at launch | yes |
| Cloud, one repository | yes | at launch; the first prompt also holds rules a synchronous SessionStart hook created, locally and in a cloud container (Evidence, AD-492 and AD-485) | yes, once the hook installs them (`reloadSkills`) |
| A project's cloud thread | no | at launch | no (task AD-437) |
| Multi-repository cloud session | no | not stated; nested rules load on demand | no (task AD-437) |

### Committed in the template, synced from the skills package

The core is authored in the skills package. A step on each template repo's Renovate apm branches copies it, at the commit the template's lock file resolves, into the template as a template-owned file, and a test in the template fails when the two differ; copier renders it into consumers, committed, under `.claude/rules/` or in `.config/<template>/` with a committed link from there. This is the shared-guidance note's blend, without its switches (Question 5), so the copy is the file as it is and copier renders it unchanged.
- **Followed by default: strong** locally and in single-repository cloud sessions; **partial** in a project's cloud threads, where the core loads at launch but the step procedures its triggers name are absent with the template skills; **unknown** in multi-repository sessions, where a committed rule at best loads on demand (inferred; no page says).
- **One source: strong.** This repo links to the source.
- **No hand edits: strong**, with the sync step automated. That step pushes to Renovate's branches in each template repo, so each needs a workflow with the GitHub App's installation token and private key, and the App's commit author in the shared preset's ignored authors (the AD-372 notes, from the note's review). A lighter first form keeps only the test and has someone copy the file on the bump PR, a hand edit in the template repo on each guidance change, which also stops that PR from merging by itself.
- **Build cost: moderate.** A custom piece and its workflow in each template repo.

### Committed in the template, authored there

Each template writes and owns the core.
- **One source: weak.** This repo isn't a template consumer, so it would keep a second copy by hand until a template applies itself here (a copier-python outbox draft asks whether that has come due), and a guidance change that names a skill is two commits in two repos.
- **Build cost: strong.** No custom piece.

### Installed with the skill, linked like the skill

The core is a folder of rule files inside the `delivery-loop` skill's own directory. `apm install --frozen` already deploys each template skill's whole directory into the gitignored `.config/<template>/.claude/skills/<name>/`, scripts and references included, so the core arrives with its skill at the version the lock file pins. The template renders one more template-owned link beside its skill links, a directory link `.claude/rules/delivery-loop` → `../../.config/<template>/.claude/skills/delivery-loop/<core folder>`; this repo's link points at `skills/delivery-loop/<core folder>`. Claude Code discovers rule files recursively and follows a linked directory, so a rule file added in a release needs no template change (renaming one is a different matter: Question 5). copier renders a link whose target is missing (Evidence, copier), and a target inside the repo loads without the approval that an outside target needs.
- **Followed by default: strong locally, partial in cloud sessions.** Locally it loads at launch after `setup`, with no hook involved, so it works where a repo's own hooks are forbidden. A local clone before `setup` lacks it, as it lacks the skills; the template's hook only runs in cloud sessions. For the link to resolve, nothing may remove the core's target while Claude Code may read it. copier-python's `skills` task, which `mise run check` runs (through `skill-links`) and the cloud hook runs too, today deletes `.claude` under its config folder before installing. So that task has to skip a tree that already matches the lock, or install aside and swap the two trees in one atomic exchange where the platform has one: two renames leave a moment with no target (Evidence, AD-492), a brief gap accepted where no exchange exists (Open question 2 gives when a local session was seen to pick up a changed target). In a fresh cloud container the link's target doesn't exist at launch, since the SessionStart hook installs the skills. On a local Claude Code, the first prompt waits for a synchronous SessionStart hook, and its context holds a rule whose target the hook created; `/clear` and compaction pick up a target that appeared later, and a later turn without tool use doesn't (Open question 2). A single-repository cloud container behaves the same.

  Cloud support is best-effort (Decision Elements). The template's SessionStart hook, which already installs the skills in a cloud session, also prints the core as `additionalContext` (within the 10,000-character limit) when the link's target didn't exist as the hook started. The `delivery-loop` leaf sets the exact condition from Open question 2's test: which session sources to print on, and whether a second copy after a resumed or compacted session is better than none. The hook prints the whole core. A rule the repo excludes in `claudeMdExcludes` can therefore reach a cloud session's first context beside the repo's own form, until the next re-read from disk applies the exclusion. That is a stated gap of cloud sessions, not worth a settings parser in the hook. Where repo hooks don't run (a project's cloud threads, multi-repository sessions) the link dangles. The core is then expected to be absent, as the skills it points to are. A local session skips a dangling rule link silently (Open question 2); whether those sessions do the same is untested. AD-437's route for template skills in those sessions can carry the core too, if it also makes the core's rule link resolve there (or renders an equivalent).
- **One source: strong.** One folder, inside the skill it governs (tenet 7).
- **No hand edits: strong.** The link's path is stable, so a guidance release is a skills package release like any other: no step in the template repo, and nothing new in consumers.
- **Build cost: strong.** Once per template: one link, a change to the `skills` task so it doesn't remove the target, and a few lines in the cloud SessionStart hook that print the core. No step runs on update branches, and nothing runs in the template repo's release path.

### Installed and committed in each consumer by APM

`apm install` deploys the core to `.claude/rules/` and a step on each consumer's update branch commits it. The shared-guidance note rejected this route: the step runs in every consumer on every update, needs the lock-refresh separation of new config from the write token, and leaves a new repo without the rules until its first template update. Nothing found here changes that.

A variant puts the core in the package's `.apm/instructions/` instead of the skill's directory. APM deploys it to `.config/<template>/.claude/rules/` beside the nested manifest, and the template links to it there (Evidence, APM). It adds nothing over the file in the skill's directory. It splits the core from its skill (tenet 7), and it leaves open whether a frozen install accepts a lock entry that gains rule files after a tag bump. In this repo it would also deploy a second copy of the core, from the package's own `.apm/`.

### Compiled into `AGENTS.md` by APM

`apm compile` folds the package's instructions into a marked, managed section of each consumer's `AGENTS.md`, keeping the repo's text outside the markers; a step on each consumer's update branch recompiles and commits, and `check` fails when the section is stale.
- **Other agents: strong.** Every agent that reads `AGENTS.md` gets the text.
- **No hand edits and build cost: weak.** At APM 0.36.1 the managed section exists only for `AGENTS.md`, and it is switched on by `compilation:` settings read from an `apm.yml` at the repo root, which a consumer doesn't have; the target comes from the nested manifest, and the `claude` target writes `CLAUDE.md` with no managed section (Evidence, APM). So each consumer needs a root manifest stub, a compile step on every update branch kept apart from the write token, and a staleness check.
- **Overrides: weak.** Compile's `exclude` removes whole directories, so a repo can drop all of a package's instructions but not one.
- **Coexistence: partial.** LID's block and the repo's own text sit outside the markers; the shared-guidance note found that compile's build ID changes the section whenever the repo edits its own text, so each such edit needs a recompile.

### Selection

**Installed with the skill, linked like the skill**, with the template's SessionStart hook supplying the core in a cloud session's first context as a best effort. The selection was conditional on the local half of the test in Open question 2, which found that a local session skips a dangling rule link silently.

The two leading routes rate alike on One source and No hand edits, and locally on Followed by default. The committed-and-synced route rates higher on Followed by default only in cloud sessions, which are supported as far as practical rather than designed around. The selected route rates higher on Build cost: the committed route needs a workflow in each template repo that holds the GitHub App's private key and pushes to Renovate's branches, and commits a generated copy of the core into each template. The selected route needs neither, needs no hook where the process runs locally, and ties the core's reach to its skill's: where the skill can run, the core is loaded.

The costs it accepts against the committed route:
- a local clone before `setup` has no core;
- in a fresh cloud container, the core depends on the hook installing its target, so a session whose hook fails loses it, and where the hook also prints the core, a rule the repo excludes can load there beside the repo's own form until the next re-read;
- in a project's cloud threads, the committed route would load the core at launch, and its rules on commits, checkpoints, the review-loop obligation and the backlog would hold even without the skills, while the selected route loses them;
- in a cloud session, it rests on behaviour observed on Claude Code 2.1.345 in one single-repository container (Open question 2), which a later version could change, and a resumed session wasn't tested.

In multi-repository sessions neither route is known to load the core.

Project threads aren't in use in these repos yet, so their gap is accepted and stated for now. The cloud-session results of Open question 2's test set how the hook prints, and a poor result there is a stated cloud gap. In either of these cases Question 3 goes back to the developer, with the committed-and-synced route as the likely answer:
- project threads come into use before AD-437 settles how skills reach them;
- the test finds that a dangling rule link warns, fails or prompts in a local session, as it would in every clone before `setup`. Claude Code 2.1.345 skips it silently (Open question 2); a later version that doesn't reopens this.

## Question 4: Tenet 9

[Tenet 9](../high-level-design.md#tenets) draws a line between two kinds of guidance. Information that is the same every session goes in committed instructions, where git review covers it. A SessionStart hook reports only what can change between sessions. The tenet names the project's `AGENTS.md` as the home of the first kind, but it was written to separate committed instructions from a hook's live report. It was not meant to make `AGENTS.md` the only place instructions common to every session may live. Read as written, though, it would forbid the core's rule files.

### Clarify the tenet's wording

The tenet keeps its line between committed instructions and a hook's live report, and names the homes the first kind has: the project's `AGENTS.md`, and rule files that load by default. The repo's own rules stay in its `AGENTS.md`. Guidance a template ships reaches git review where it is written, in the skills package, and as the pinned version in each consumer's lock file. Other agents get a pointer line in the repo's `AGENTS.md`, added once at onboarding, that names `.claude/rules/` as where shipped rule sets load. Where LID's block sits in a separate `CLAUDE.md`, the line goes there too. The line names the folder, not one rule set, so a later rule set needs no new line, and releases never need it edited. A hook may deliver shipped guidance where the file it would load isn't there yet, which is a fallback for loading and not live state. The wording covers any guidance a template ships as rule files, not only the process core: the path-scoped code-authoring rules (AD-173) and the knowledge-page authoring rules (AD-258) are template-shipped rule sets in waiting. Each of them chooses its own packaging when it is built; the packaging this doc selects (rule files inside the owning skill, one directory link per skill) is the process core's.
Other agents read the core when they follow the pointer, not by default; Claude Code is the hard target (the shared-guidance note's H3), and tenet 8 lets Claude Code features in where they pay.

### Selection

**Clarify the tenet's wording.** No separate option is needed to hold the tenet for all agents: putting the shared text inside each repo's `AGENTS.md` takes the compile route, rejected under Question 3. The clarified wording: "**Committed instructions for what agents should know, hooks for live state.** Information that is the same every session (what exists, where it is, the rules for using it) goes in instruction files that load by default and that git review covers: the project's `AGENTS.md`, and rule files, such as those a template ships at a pinned version, that `AGENTS.md` points to. A SessionStart hook reports only what can change between sessions, or supplies shipped guidance its session couldn't load at launch, and otherwise stays silent." The HLD's tenet also covers skills that must run at a certain point, which this decision doesn't weigh; the HLD's key decision on those skills does.

## Question 5: Overriding a shared rule

A consumer may want to keep its own form of one shared rule, such as letting agents commit on work branches instead of drafting commit messages for the developer. Claude Code defines no precedence between instruction files: when two conflict, the model may follow either (Evidence, Claude Code). So an override that works must remove the shared rule from what loads, not contradict it in the repo's own file.

### Copier switches from the start

Each overridable rule sits inside a Jinja condition on a copier question, as the shared-guidance note proposed.
- **Coexistence: strong**, for the rules offered.
- **One source and no hand edits: weak.** The source becomes a template file, so it can no longer be loaded as it is by this repo or by an install, and must be rendered; a release that adds or renames a switch needs a matching edit to each template's `copier.yml`. A renamed question silently reverts every consumer that set it to the default, unless the new question's default reads the old answer (Evidence, copier).

### Per-rule files, each linked and dropped by a switch

The core is split into one file per overridable rule, each with its own committed link under `.claude/rules/`, dropped by a templated exclusion.
- **Coexistence: partial.** `copier update` never deletes a symlink, so switching an override on in an existing repo leaves the old link for a person to delete, or both rules load (Evidence, copier).
- **No hand edits: weak.** Each new or renamed rule file needs a template link edit.

### Per-rule files, excluded in the repo's own settings

The core is a folder with one rule per file, reached through one linked directory (Question 3). A repo that differs from a shared rule lists that rule's file in `claudeMdExcludes` in its own `.claude/settings.json`, and writes its own form of the rule in its own instructions. Claude Code matches an excluded rule by its path under `.claude/rules/` or by its link target (Evidence, Claude Code).
- **Coexistence: partial.** Exactly one rule is dropped, from a repo-owned file that no template update edits, with no copier switch and no leftover link. Multi-repository sessions read only plugin settings from each repo, so there the shared rule would load beside the repo's own if the core loaded at all. A project's cloud threads don't apply a repo's permission rules, hooks or `env`; the docs don't say whether they apply `claudeMdExcludes` (Evidence, Claude Code). Under the selected route for Question 3 the core doesn't reach either kind of session. In a single-repository cloud session the hook prints the whole core, so an excluded rule can load in the first context beside the repo's own form until the next re-read from disk (Question 3), a stated cloud gap.
- **Rule file names become an interface.** A consumer's exclusion names a rule file (and, when written against the link target, the core's folder). So a release that renames, splits or removes one silently makes the exclusion match nothing, and the shared rule loads again beside the repo's own form, with nothing to report it. A major version signals the change but holds nothing back, since this package's majors automerge like any update (tenet 6; the shared preset holds only LID's bumps). So a check contains it. The template's link check fails when an entry of the repo's committed `claudeMdExcludes` that names a path under `.claude/rules/`, or the core's link target, matches no file. A template update that renames a rule file then stops in CI in exactly the consumers that override it. Renaming, splitting or removing a shipped rule file, or renaming the core's folder, is also a major version, as the HLD's Versioning paragraph already makes renaming or removing a skill. This is the same failure as a renamed copier question, caught by a check instead of a migration.
- **One source and no hand edits: strong.** The source stays plain Markdown that every repo, this one included, loads as it is; a release that adds a rule file needs no template change.
- **Fits the Non-Goals: strong.** The template offers no option; the setting is Claude Code's own.

### One core file, no switches

The core ships as one plain file. A repo that differs from a shared rule deletes the template-owned link, which stays deleted on update (Evidence, copier), or excludes the file in its settings. (Retargeting the link at the repo's own file likely survives update as a local edit, a reading of copier's source that no test confirms.) Either way the repo drops the whole core, and keeps its own copy of the rules it still wants, which no longer updates.
- **Coexistence: weak** for the repo that differs.
- **One source and no hand edits: strong.**

### Selection

**Per-rule files, excluded in the repo's own settings.** It drops one rule without a copier switch, a template change per rule, or a hand-kept copy of the rest, and it costs the source nothing. The cost it accepts is that rule file names become an interface, kept by the template's check and signalled by a major version. Its gaps, in multi-repository sessions and possibly in project threads, are where the selected delivery doesn't load the core at all; in a cloud session's first context it is a stated gap. They would matter under the committed-and-synced route, and under any AD-437 route that brings the core into those sessions (Open questions).

## What it obligates

- **The HLD** records the process component:
  - "Process guardrails" names it in place of the planned review-wave orchestration and spec-review loop, and says process guidance also ships as always-loaded rule files, not only as skills, hooks and checks. Its list of the process, and the key decision "A session stops for the developer at three checkpoints", say that a repo's developer chooses its cadence (in a rendered repo, through the `checkpoint_cadence` copier question): every phase by default, three checkpoints, or the two experiments for greenfield repos, delivery only and none. The three-checkpoint cadence becomes the question's default only after AD-403. Process guardrails also says that the process degrades gracefully where custom hooks can't be installed (every step and check of the result still runs; protected gate state and sealed commit messages need hooks), and that cloud sessions are supported as far as practical. The same line also says that test properties are checked on the result while the order of work stays a prose default, defines "review waves until convergence" as the review-wave decision's loop, and is checked against the enforcement decision (items taken from AD-159);
  - the Components table's "Process hooks" row becomes a "Process" row linking the sub-HLD, and the copier-python and Skills package rows add the core's link and the SessionStart hook's delivery of the core;
  - a key design decision records Questions 2, 3 and 5 with their alternatives, and tenet 9 takes the clarified wording;
  - "Template skills are pinned by the template" adds the core's link, the list under "Every repo lays out its skills the same way" names it, and "Claude Code hooks ship in the plugin; delivery to consumers is decided with the process hooks" names the gates-and-hooks leaf;
  - the Versioning paragraph adds a shipped rule file renamed, split or removed, and the core's folder renamed, to the changes that make a major version. The "Zero hand edits per release" success metric adds two by-design exceptions: a skills package release that renames the core's folder (its template PR needs the link edited), and the template update that carries a renamed, split or removed rule file or a renamed core folder (consumers whose `claudeMdExcludes` names the old path edit the exclusion);
  - every other mention of "process hooks" in the HLD, in `docs/intent/` and in task bodies under `backlog/` is updated to the gates-and-hooks leaf (found with `grep -rniE 'process[- ]hooks' docs backlog`; the dated prior-art notes stay as they are). This includes the parallel-sessions decision's alternatives, AD-152 and AD-215, and the task tracker LLD, the last a cascade into another segment.
- **Tasks are created:**
  - for writing the `delivery-process` sub-HLD under `docs/intent/delivery-process/`, and for the `delivery-loop` leaf's first slice, which depends on it;
  - for Open question 2's test, as two tasks, its local half and its cloud half, unless a half runs before the ruling is recorded. The first-slice task depends on the local half, and the copier-python draft is blocked on both. A result that reverses Question 3 goes back to the developer;
  - for the multi-turn cadence scenarios (stopping where the slice's cadence says and nowhere else, going on between stops, logging defaults, and the escalation rule under "none"), for each cadence the template offers, depending on the first-slice task and on AD-136, which pins pytest-claude-code-evals;
  - for judging the two experimental cadences: from the *Checkpoint* rows of the greenfield repos that ran them and from the multi-turn cadence scenarios, the developer rules whether either is offered beyond greenfield repos. It depends on the cadence-scenarios task, like AD-403;
  - for judging the LLD probes' trial: once enough probe runs are in the review log, the developer rules whether they work well enough to ship, and a kept probe moves into the `delivery-loop` skill.

   Every build task in the Question 1 table not already behind one that has the edge gains a dependency on the sub-HLD task, so that none is built before the design it builds into exists, including those ready today (AD-181.1, AD-182, AD-183, AD-191): AD-160, AD-163, AD-175, AD-181, AD-181.1, AD-182, AD-183, AD-191, AD-214 and AD-215 at least. AD-239 and AD-468 gain a dependency on the first-slice task, and AD-152 on AD-215. AD-180 is folded into the first-slice task and closed with it.
- **The `delivery-loop` leaf's first slice:**
  - moves this repo's process rules into the skill as the appendix sorts them, links this repo's `.claude/rules/` entry to the core, and leaves `AGENTS.md` with this repo's own rules, its cadence line and the same pointer line a consumer gets at onboarding, so there is one copy;
  - adds the rule link to the repo-setup LLD's skills layout and its specs, a cascade into that segment;
  - brings in AD-180's stop-summary rule and the brief-writing lessons held on AD-372;
  - ships the delivery checkpoint's wording as it stands before AD-185's trial; if that trial is running, this repo keeps the trial form by exclusion (Question 1);
  - adds single-prompt evals for the core's step triggers: each seeds a repo at one step and checks that the agent reads the reference the trigger names. Multi-turn scenarios for the cadence itself (stopping at the three checkpoints, going on between them, logging defaults) wait for pytest-claude-code-evals, and AD-403's verdict waits for them too;
  - writes the shipped text to stand in a rendered repo. Anything it cites from this repo (the review log's row format, for one) moves into the skill. A core rule or trigger that names something a rendered repo may lack (the backlog, the task tracker, the review log) is stated as applying where the repo has it;
  - changes no rule's meaning for this repo, except that a cadence asked for in the session, a stop at every phase among them, holds for the rest of the slice rather than the session, and that the repo's checks run before each review wave as well as at hand-back; a rule whose meaning should change goes through its own decision.
- **The tasks** are re-scoped as the Question 1 table says:
  - AD-214 becomes the review orchestrator's document mode and gains dependencies on AD-175 and AD-178;
  - AD-215 keeps the design of hook delivery, under the constraint that the process degrades gracefully without hooks: every step and check of the result still runs, and what needs a hook (protected gate state, sealed commit messages) is stated as unavailable there. AD-152, the developer's ruling on that delivery, is done when the gates-and-hooks leaf records it;
  - AD-173 and AD-258, which wait on this ruling for how their rule files reach repos, cite the amended tenet. Where their template delivery builds on the `delivery-loop` leaf's route, that part is split out and depends on the first-slice task, leaving their in-repo rule files unblocked;
  - AD-159, which would add the process mechanisms to the HLD as separate planned components, gives its process items (review-wave orchestration, the test-property checks, the testable-design procedure, gate and rung components) to the slice that records this ruling. The same slice takes AD-159's three items on the HLD's "Process guardrails" line (see the HLD bullet above). AD-159 keeps path-scoped rules, commit lint and naming the open limits, and gains a dependency on AD-372. AD-190, one of the test-property checks, stays with the LID traceability tooling it builds on (AD-156, AD-189), and the test-evidence leaf reads its result;
  - AD-185 writes its change to the delivery checkpoint as a repo rule now. Once the checkpoint rule is in the shipped core, the trial overrides it the Question 5 way (an exclusion plus the trial form in full), not by editing the shipped rule;
  - AD-403 gains a dependency on the multi-turn cadence scenarios' task, and is judged from them and the review log;
  - AD-437 gains the requirement that its route for template skills in project threads and multi-repository sessions also makes the core's rule link resolve there, keeping the repo's `claudeMdExcludes` effective there (for example by leaving out the excluded files), or says that the core stays absent or that overrides don't hold there. If project threads come into use in these repos before AD-437 is done, Question 3 goes back to the developer (Open question 1).
- **copier-python** gets an outbox draft:
  - render the core's link beside the skill links, and have its `skill-links` check also report a dangling link under `.claude/rules/`;
  - keep its `skills` task, which `check` and the cloud hook both run, from removing the core's target, and have its cloud SessionStart hook print the whole core when the core's link target didn't exist as the hook started, on the sources the `delivery-loop` leaf sets from Open question 2's test (Question 3);
  - have the `skill-links` check fail on a `claudeMdExcludes` entry that names a path under `.claude/rules/`, or under the core's link target, and matches no file (Question 5), and link the task tracker in `.claude/skills/` and `.agents/skills/` (no draft does yet);
  - ignore the paths the shipped rules write to (`commit-message.md`, and the scratch folder for review waves and decision logs);
  - add the `checkpoint_cadence` question with its four answers (default: every phase), with help text that states each answer's mechanism, the risk, the terms for spec forks and hard-to-undo actions that Question 2 names, and which answers are experiments, and the rule file it renders naming the answer, every phase included (Question 2);
  - add the pointer line to the onboarding steps.

  The new draft is blocked on the first-slice task, on the skills package release that carries the core, and on both of Open question 2's test tasks. Every piece of it works where a repo's own hooks are forbidden, except the cloud print, which such an environment doesn't need. The existing draft on carrying the checkpoint cadence to rendered repos is re-scoped to changing the question's default to three checkpoints, and stays blocked on AD-403. It also settles how a render or update that never shows the question is treated. It doesn't count such an answer as authorization unless it says why that meets LID's "expressly authorized". The draft on template-provided `AGENTS.md` fragments is re-scoped: commit drafting and the README re-read now reach consumers through the core and a step reference, and only repo-specific rules such as public content stay open there. The rules that name the backlog and the task tracker become useful in a consumer once the backlog-scaffolding draft and the task tracker's link land.
- **The checkpoint decision's** last obligation, that the form this takes in other repos is settled with the process component's boundary and delivery, is discharged by this ruling. That decision also records the two experimental cadences, delivery only and none, as options for greenfield repos, with the rules Question 2 gives them. The review-wave decision notes that under "none" a session rules patch on a loop's first escalation and stops at a second. The review log's README has each *Checkpoint* row name the cadence it ran under, and says that under a cadence with no delivery checkpoint the row is written at the last loop's stop. `AGENTS.md`'s Review waves rule stops saying that the form other repos get waits on AD-372.

## Open questions

1. **Project threads.** A project's cloud threads run no repo hooks, so under the selected route the core doesn't reach them. They aren't in use in these repos yet, so this is a stated gap. It is revisited when they come into use, or when AD-437 settles how template skills reach them. Multi-repository sessions are uncertain under either route.
2. **What Claude Code does with the core's link before its target exists.** A short test settles the untested behaviours.
   - **The local half** is settled: a dangling rule link is skipped silently (Evidence, Claude Code, tested 2026-12-10 on 2.1.345). The first slice can build on the link. A later Claude Code version that warns, fails or prompts on it sends Question 3 back to the developer (Selection).
   - **The cloud half** sets how the hook prints, and a poor result there is a stated cloud gap, not a reason to reverse. It checks the questions below. The first three were answered on a local Claude Code 2.1.345 (Evidence, AD-492) and confirmed in a single-repository cloud container on the same version (Evidence, AD-485). On that version, then, the core loads from disk in a cloud session once the hook has installed its target, so a print at startup, after `/clear` or at compaction is a second copy; neither run tested a resumed session. The `delivery-loop` leaf sets the print's sources from this:
     - whether rule files load before or after a synchronous SessionStart hook. If after, the hook's print is dropped. Locally, the first prompt waits for the hook and its context holds a rule whose target the hook created, so the print would duplicate the core. A cloud container's first context held both the rule and the print;
     - whether the re-read at compaction or after `/clear` picks up a rule whose link target appeared after launch. If it doesn't, the hook also prints on `compact` and `clear`; if it does, printing then would duplicate the core. Locally and in a cloud container, both `/clear` and `/compact` pick it up, and a later turn without tool use doesn't;
     - whether a compaction re-read can run while the reinstall in the `skills` task is running, and whether a reinstall that skips a matching tree or installs aside and swaps keeps the target readable throughout. A re-read that finds the target missing drops the core silently (the local half). Locally and in a cloud container, a reader polling through the link saw no failed read when each reinstall swapped the trees with one atomic exchange, and failed reads when it deleted and reinstalled or used two renames, so the `skills` task skips a matching tree, or swaps by exchange where the platform has one (Question 3);
     - whether a project thread applies a repo's `claudeMdExcludes`. Not testable while project threads aren't in use in these repos (2026-12-11); it is tested when they come into use (Open question 1).

## Evidence checked for this decision

Checked on 2026-12-08 to settle the shared-guidance note's open preconditions and the facts the options rest on.

**Claude Code** (docs at `code.claude.com/docs/en/<page>.md`, read 2026-12-08):
- Rules without `paths` load at launch, like `.claude/CLAUDE.md`; rules in a subdirectory's `.claude/rules/` load on demand (memory.md, "Rules without `paths` frontmatter are loaded at launch"). Unscoped rules are re-injected from disk after compaction (context-window.md). Subagents load project rules, except the Explore, Plan and web-fetch agents and any with `omitClaudeMd` (sub-agents.md).
- Rule files in `.claude/rules/` are discovered recursively. The `claudeMdExcludes` setting skips instruction files by glob from any settings layer (user, project, local or managed), and matches a rule reached through a link, whether the file or its directory is the link, by either its path under `.claude/rules/` or its target (memory.md, "Exclude specific CLAUDE.md files"). A project's cloud threads don't apply a repo's permission rules, hooks or `env` from `.claude/settings.json`, and the docs name no other keys, so whether they apply `claudeMdExcludes` isn't stated (claude-projects.md). Self-hosted threads apply none of the file. Multi-repository sessions read only `enabledPlugins` and `extraKnownMarketplaces` from each repo (settings.md).
- `.claude/rules/` follows symlinks. A link whose target is outside the working directory is treated as an external import and needs approval in a dialog; one inside the repo doesn't. The docs don't say what a dangling link does; the test below settles it for a local session. On Windows a committed symlink checks out as a text file unless `core.symlinks` is on (memory.md).
- Claude Code reads `AGENTS.md` only when no `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` exists at or above the working directory, unless one of them imports it (`@AGENTS.md`) or is a symlink to it, and a repo's own settings can't change that (memory.md, from v2.1.277).
- A project's cloud threads load each repository's root `CLAUDE.md` and `.claude/rules/` and its committed skills, and run none of its hooks (claude-projects.md, "What threads pick up"). Threads skip repository skills in some cases: threads started before 2026-10-01, a repository whose name starts with a dot, and self-hosted environments. Multi-repository sessions start in the directory above the clones and run no repo hooks (settings.md); no page says which instruction files load from each clone.
- Single-repository cloud sessions run the repo's SessionStart hooks, and skills a hook installs need `reloadSkills` to be present at the first prompt (hooks.md). A SessionStart hook's `additionalContext` carries up to 10,000 characters.
- No precedence is defined between instruction files: they are concatenated, and where two conflict the model "may pick one arbitrarily" (memory.md).
- No documented way keeps a skill loaded in the main session.

**Claude Code 2.1.345, local interactive session** (tested 2026-12-10 on Linux, under a pseudo-terminal with the screen captured, in a scratch git repo with `CLAUDE.md`, a plain rule file `.claude/rules/own.md`, and a directory link `.claude/rules/delivery-loop` → `../../.config/template/.claude/rules/delivery-loop` whose target was missing; each file held a distinct codeword):
- With the link dangling, the session starts with no warning, error or prompt on screen, and the debug log (`--debug-file`) doesn't mention the link. Only the folder-trust dialog that any untrusted folder shows appeared, at the first launch. `/memory` lists `CLAUDE.md` and `own.md`, and the model reports both codewords: the dangling link is skipped and the other rules still load.
- With the target created (a directory holding one rule file), the next launch loads that rule with no approval dialog. `/memory` and the debug log name it by its target path (`.config/template/.claude/rules/delivery-loop/commits.md`), not by its path through the link, and the model reports its codeword. It loads the same way with the target gitignored, as a consumer's `.config/<template>/` is.

**Claude Code 2.1.345, local interactive session, rules around a SessionStart hook** (AD-492, tested 2026-12-11 on Linux 7.0, with the same pseudo-terminal method and the same scratch repo layout, the link's target missing and gitignored at launch):
- A synchronous SessionStart hook that slept, then created the target and its rule file: the debug log's one "Loaded N CLAUDE.md/rules files" line, written before the hook created the target, lists no core rule. Yet `/memory` lists the rule and the model reports its codeword at the first prompt, whether or not `/memory` ran first. A prompt typed 3 seconds into a 20-second hook waited for it to finish, and its context held the rule. When the hook also printed `additionalContext`, the model reported both the rule's codeword and the print's: two copies.
- With no hook, a target created partway through the session isn't picked up on later turns. After `/clear`, and after `/compact` (the log shows a compaction request), the model reports the rule's codeword.
- A reader process opening and reading the rule through the link in a loop for 10 seconds per method, while a writer reinstalled the target over and over (stdlib Python 3.14, on local disk): deleting the target and writing it again failed 1,994,018 of 2,365,410 reads; writing the new tree aside and renaming the old away and the new in failed 94,436 of 1,430,453; writing it aside and swapping the two with one `renameat2(RENAME_EXCHANGE)` failed none of 1,422,333. That call is Linux-only; macOS has `renamex_np` with `RENAME_SWAP`, not tested here.

**Claude Code 2.1.345, single-repository cloud session** (AD-485, run 2026-12-11 from the developer's account in a fresh container on Linux 6.18, on a throwaway private repo with AD-492's layout: the link's target gitignored and missing at clone, and a synchronous SessionStart hook that creates it and prints a codeword of its own as `additionalContext` when it was missing; rules added mid-session by a script that never showed the session their codewords):
- The hook ran at startup, found the target missing and created it in 3 seconds. At its first prompt the session reported the rule's codeword and the print's: two copies of the core. Before its first reply the session made one tool call, which listed file names only, so a re-read during that turn isn't ruled out.
- A rule added mid-session was absent on the next turn without tool use, and present after `/clear`. Another, added after that, was present after `/compact`, sourced by the session to its file. The hook ran again on `clear` and on `compact`, found the target in place, and printed nothing.
- The swap test in the container (Python 3.13): deleting and writing again failed 3,749,357 of 3,952,532 reads; two renames failed 36,762 of 1,919,626; one `renameat2(RENAME_EXCHANGE)` failed none of 1,861,524.
- Whether a project thread applies `claudeMdExcludes` wasn't tested: no project threads are in use in these repos.

**copier 9.19.1** (source at tag v9.19.1, `copier/_main.py`):
- A path that a newer template version excludes is kept in an existing consumer and no longer updated (`:1425-1428`; upstream test `test_exclude_added_in_new_version`).
- When a consumer's answer change drops a path, update deletes a regular file, even one with local edits, but never a symlink (`_remove_old_files`, `:1985-1990`, `:1987-1988`, `:2000-2001`).
- With `_preserve_symlinks`, a link is recreated from its target text, and a missing target is fine (`_render_symlink`, `:1023-1064`; upstream test `test_copy_symlink_missing_target`). A target the template changes is overwritten on update.
- A path the consumer deletes stays deleted on update (`:1449-1462`, `:1483-1485`).
- A renamed question's stored answer is dropped and the new question takes its default; a default that reads the old answer carries it across without a migration.
- None of these needs `--trust`, which gates only extensions, tasks, migrations and outside external data (`:309-328`).

**APM** (source at v0.36.1, 784d778, the version this repo pins; compared with v0.35.1, 787a97c, which copier-python pins):
- This repo's package is classed as a skill bundle, not a plugin, because its `apm.yml` declares dependencies (`models/format_detection.py:453-472`); copier-python's lock records `package_type: skill_bundle`. A dependency is cloned whole, without `.git` (`deps/github_downloader.py:1966-2008`). This settles the shared-guidance note's open package-type question: nothing drops `.apm/`.
- Instructions in `.apm/instructions/*.instructions.md` deploy for the Claude target to `<deploy root>/.claude/rules/<stem>.md` (`integration/targets.py:838-847`, `integration/instruction_integrator.py:237-241`), whatever the package type (`install/deployable_source_plan.py:212-213`). The deploy root is the directory `apm install` runs in, so under a nested manifest it is `.config/<template>/` (`core/scope.py:165-175`). Since 0.36.0, install skips an unmanaged file of the same name with different content unless `--force` is given (`instruction_integrator.py:454-476`).
- `apm compile` folds dependency instructions in after the project's own (`primitives/discovery.py:184-222, 283-369`). At 0.36.1 the `claude` target writes only `CLAUDE.md`, with no managed section and never over a hand-written file (`core/target_detection.py:264-308`). The managed section exists only for `AGENTS.md`, and its `compilation:` settings are read from the deploy root's `apm.yml` even when the sources come from a nested manifest under `--root` (`compilation/agents_compiler.py:185-197`). Its `exclude` setting removes whole directories, and dependency scanning applies no file filter (`compilation/inventory.py:61-87`).
- The plugin layout's normalization maps no rules or instructions (`deps/plugin_parser.py:1194-1215`).

## Appendix: where today's working rules go

Each working rule in this repo's `AGENTS.md` (as of this decision), sorted under the selection in Question 2. *Core* is the always-loaded file; *step* is a reference the `delivery-loop` skill loads at a named step; *script* is a mechanic a script takes over once built (until then the rule stays in its step reference); *repo* stays in this repo's own `AGENTS.md`; *other skill* moves to the skill that owns that step.

| Rule | Goes to | Why |
|---|---|---|
| Commits | core | Applies at every slice's end in every repo; acting against it changes the developer's git state |
| Checking the staged tree | repo, with the general method in a step | The failing test names are this repo's; checking the staged tree with `git archive $(git write-tree)` is general, at hand-back |
| Running the checks | step (review loop and hand-back) | `mise run check` is every template's entry point; running it before each wave keeps a failing check at hand-back from costing a wave |
| Checkpoints, decision log, overturning defaults | core for the cadences (Question 2) and the rule to log defaults, each cadence applying where the developer names it (in a rendered repo, the `checkpoint_cadence` copier question); step for the log's format and what a checkpoint presents; repo for this repo's cadence line | The stops govern the whole session; the choice is the developer's, not the shared core's (Question 2); the format matters only when writing a row or holding a checkpoint |
| Spec-review findings | step (review loop) | Matters only inside a review loop |
| Review waves, steps 1 to 5 | core: that every slice, spec change and prior-art note clears a loop before its commit; step: the procedure; script: snapshots and the wave count | The obligation holds everywhere; the procedure is long and needed only while running a loop |
| Spec markers | step (hand-back) | LID-specific; markers need only be right in the commit |
| Specs before a prior-art search | other skill (prior-art search) | Applies only before that skill's search |
| Skill limits in briefs | step (briefs) | One step |
| Review log | step; script once the ledger generates the log | One step; the parts about eval results and `manual.md` are this repo's (repo) |
| LLD probes | repo, until the probe-trial task keeps them | On trial here; once kept, their prompts and the rule that runs them move into the `delivery-loop` skill (Question 1) |
| Tenet citations | repo | About this repo's HLD |
| README | step (hand-back) | General, one step |
| Tasks | core for "outstanding work goes in the backlog", with the general parts the task tracker doesn't hold (an open or deferred spec has a task; a question the developer can answer is asked in the session); repo for this repo's own conventions; the task tracker skill already carries the rest | The task tracker already carries the procedure; the always-on part is short ([`delivery-loop` leaf](../intent/delivery-process/delivery-loop/delivery-loop-design.md), Decisions) |
| Which segment owns a file | step (starting a change) | LID navigation, one step |
| Wiki, tool feedback, supplied papers | repo | This repo's conventions, not yet part of the shipped process |
| Public content only | repo | This repo is public; another repo's rule differs |
| Subagents | step (briefs), with the harness lessons held on AD-372 | Long, and needed only while writing a brief |
| Script tests | repo, until path-scoped rule files are designed | A code-authoring convention, the HLD's planned path-scoped rules |
| Scratch runs of pinned tools | repo | Rests on this repo's mise `[env]` |
| Clash prompts | repo | A per-machine tool on trial here (HLD, Parallel sessions) |

The core then holds four rules (commits, the cadences and logged defaults, the review loop's obligation, the backlog) plus the step triggers.
