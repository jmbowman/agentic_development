# High-Level Design: agentic_development

## Problem

The aim is to push how much one developer can deliver, quickly, as high-quality, maintainable software by directing coding agents. Building a complete system for that from scratch would take years. But the pieces exist: specification methods, review techniques, enforcement mechanisms and research findings, each strong in one part of the software lifecycle and scattered across many projects and papers. Assembling the best of them, and building only what's missing, makes the system good early and better over time.

When coding agents write most of a project's code, they write it faster than a developer can review line by line. The quality has to come from the process and its guardrails, not from a human reading every diff:

- strict lint and type checks that run constantly;
- tests that come first;
- review by agents before each commit.

Each repo needs the same baseline of tools and config, and keeping that baseline consistent by hand fails in three ways:

- **Copies drift.** A repo set up by copying last month's files misses this month's fixes.
- **Changes need hand edits everywhere.** When the baseline adds a file or a tool, each repo has to be edited separately, so most never are.
- **Guardrails don't hold on their own.** Agents skip steps that live only in prose: they write code before tests, stop reviewing early, and relax a check rather than fix the code.

## Approach

This repo holds two things. One is the shared pieces that other repos reference by version. The other is the design of the whole system. Components that live in other repositories keep their own design docs, which point back here. Each part of the system is chosen by searching for the best existing piece for that part of the lifecycle, recorded in a prior-art note, before anything is built.

### Copied baseline: copier templates

Files a repo must contain (tool configs, hook definitions, task definitions) are rendered into it by a copier template and committed. Renovate's copier manager proposes an update for each template release. It runs `copier update`, which replays the repo's own edits onto the new version. Templates live in their own repositories, one per layer, starting with [copier-python](https://github.com/jmbowman/copier-python).

Every file a template renders has one owner:
- **Template-owned** files are re-rendered on each update. A repo changes them through copier answers; a hand edit is a last resort that signals a missing answer.
- **Repo-owned** files are rendered once as a starting point and then belong to the repo. copier's `_skip_if_exists` leaves them alone on update and recreates them only if deleted.

### Referenced pieces: versioned by tag in this repo

Where a tool can pull shared config by reference, the repo holds only a small reference pinned to a release tag of this repo, and the shared content lives here:
- CI is a GitHub reusable workflow (`workflow_call`), and each repo's own workflow is a short stub that calls it.
- Renovate config is a shared preset, which each repo's Renovate config file extends.
- Agent skills shared by every repo ship as an APM package, which each template pins in its own `apm.yml`.

Renovate's own managers bump those references (github-actions for the workflow, renovate-config for the preset, apm for the skills package in each template repo), so each update arrives like any other dependency update.

### Process guardrails: skills, rules and hooks

The development process (spec-driven with LID, tests first, review waves until convergence, checkpoints for the developer at a cadence each repo's developer chooses, a commit per slice) gets skills, always-loaded rule files, hooks and checks of the result that enforce the parts agents tend to skip. The guardrails are protected state and checks of each step's result, not a phase state machine ([decision](decisions/enforcement-model.md)). Test properties (each added test failed on the base tree, the green survives a re-run with only the source changes, tests citing a spec ran and passed) are checked on the result, while the order of work stays a prose default ([decision](decisions/test-first.md)). Review waves until convergence means fresh, full-scope waves until a separate triage agent accepts nothing worth fixing ([decision](decisions/review-wave-stopping.md)).

The **process component** ([decision](decisions/process-component.md)) treats these as one process whose parts share one data model: the slice, the checkpoint, the review wave, the finding and the ruling. It is designed as a sub-HLD, [`delivery-process`](intent/delivery-process/delivery-process-design.md), which defines that vocabulary, the flow between steps and the review ledger's record as the contract its leaves read and write. Each mechanism is a leaf beneath it, designed when it is built:
- **`delivery-loop`:** the shipped skill of the same name, and how its guidance reaches repos, this one included;
- **review ledger:** the ledger's records, the review log generated from them, the stop and escalation check, and overhead reports;
- **review orchestration:** lenses, the dispatch plan, the verdict format, triage and routing findings back up the arrow; its document mode is the spec review around LID's design phases;
- **gates and hooks:** the sandbox baseline that protects gate state, the hooks that record state into it, the commit and pull-request gates, the autonomy-rung policy with sealed commit messages, and how Claude Code hooks reach consumer repos;
- **test evidence:** the checks that added tests fail on the base tree and that the green survives a source-only re-run.

The task tracker, the session wrap-up and the LLD probes stay segments of their own, which the sub-HLD cites. A process rule on trial here, such as the LLD probes or the testable-design procedure, stays this repo's own rule until its trial keeps it, and only then moves into the `delivery-loop` skill.

The process ships as one skill in the skills package, `delivery-loop`, which builds on LID's skill: LID owns the arrow and its phases, and `delivery-loop` owns the cadence, review loops and records around them. It holds:
- **an always-loaded core,** a folder of rule files, one rule per file: the rules that apply at many points or must hold even if the skill is never opened (commits drafted for the developer, a review loop before each commit, outstanding work in the backlog where the repo keeps one, the checkpoint cadences and logged defaults), and a named trigger for each step that has a procedure;
- **an entry point** that walks a slice through LID with its checkpoints;
- **step references,** each loaded at its step: the review-wave procedure, reviewer and triage briefs, the review log's rules, fork handling and hand-back checks;
- **scripts** for the mechanics (snapshots, the ledger, the stop check) as they are built.

A repo's developer chooses when sessions stop for them, and the core holds each cadence once:
- **every phase:** LID's own stop at each design phase, with a review loop standing in for the developer at the tests and code stops and a delivery checkpoint after it; the default;
- **three checkpoints:** intake, intent and delivery, with defaults logged between them ([decision](decisions/checkpoint-cadence.md));
- **delivery only** and **none:** experiments for greenfield repos, where the aim is to see how fast and how well agents build with this process. A session stops once, at delivery, or never, with review loops and triage standing in at every phase.

A cadence other than every phase applies only where the developer names it in an instruction file the agent loads (the repo's own or their user-level file) or asks the session for it, since LID lets its stops go only by the user's express authorization. In a rendered repo that file is a rule file rendered from the answer to the `checkpoint_cadence` copier question; this repo names three checkpoints in `AGENTS.md`. Three checkpoints becomes the question's default only once its trial here keeps it. Under every cadence, a hard-to-undo action, or a question with no defensible default that the work can't go on without, still stops the session.

The process degrades gracefully where an environment forbids a repo's own hooks: the core loads, each step's procedure is reachable, and every step and every check of its result runs without a hook, at hand-back and in CI. Two things only a hook can supply are unavailable there: gate state the agent can't write, so the gates check state it could have written, and commit messages sealed from the developer's own prompt, so such a repo stays where the developer makes every commit. Cloud sessions are supported as far as practical; their gaps are stated rather than designed around.

Skills come from three sources:
- **template skills:** the skills package in this repo, which brings LID's skills as a dependency. Each template pins the package in its own `apm.yml` and renders that manifest and its lock file into consumer repos as template-owned files, so a consumer receives skill updates through template updates;
- **repo-specific skills from other packages,** which a repo declares in its own `apm.yml`;
- **skills developed in the repo,** committed as source in its own `skills/`.

Packaged skills are installed, not committed. A repo commits its manifests and lock files, and `apm install --frozen` deploys the locked skills wherever an agent or a check needs them: the `setup` task locally, a committed SessionStart hook in cloud sessions (Claude Code on the web), and the `check` task in CI. A cloud session starts from a fresh clone and doesn't install the plugins a repo's settings declare, so the hook is what gives it skills.

The first designed component is the **prior-art search skill** ([design](intent/prior-art-search/prior-art-search-design.md)). It runs before an agent recommends building, or substantially extending, a tool, library, script, subsystem or skill, and ships an always-loaded rule that says so. It searches for existing software against the underlying need, and verifies the top candidates' limitations in their source. A candidate that fails a requirement only for want of a small addition is kept and read for where the addition would go, and before concluding that nothing fits, the skill compares building with extending what it found (tenet 2). Where the need is about an approach or technique, it also searches published research (papers, surveys, theses), whose findings it reports as borrowed ideas and tags by how much of each was read. For choices that are costly to reverse, it saves a dated note with the full query log, so that "nothing fits" can be audited.

The second designed component is the **session wrap-up skill** ([design](intent/session-wrap-up/session-wrap-up-design.md)). An agent runs it at the end of a session. It proposes a home for each durable lesson from the session, following the repo's own rules for where knowledge lives. It also proposes moving agent memory that belongs in the repo into the repo's docs, lists loose ends and proposes recording the ones that name work as tasks in the repo's backlog, and records work or feedback that belongs to another repo as an outbox draft in the repo's own backlog, for the developer to deliver. It ends with a prompt that starts the next session. It writes nothing the developer hasn't chosen, apart from the commit-message draft where the repo has agents keep one, shows the exact text first of any chosen item whose writes a diff of the repo won't show, and changes no git state.

The skill ships Claude Code hooks that collect **subagent process notes** ([design](intent/subagent-notes/subagent-notes-design.md)). A subagent's friction, workarounds and surprises otherwise reach the main conversation only if its brief asked for them, and asking in the brief would change the report that skills parse. The hooks have the main agent resume each finished subagent with one fixed question, and save the reply to a per-agent notes file that the wrap-up triages like any other candidate lesson. The wrap-up checks that the hooks are active, tells the developer how to install them when they aren't, and works as before without them.

The skills' **interactive scenarios** ([design](intent/interactive-evals/interactive-evals-design.md)) check the behavior that a single-prompt eval can't reach: several typed turns, answers to the agent's question dialogs, and what lands on disk at each stop. They are pytest tests, run by hand like the evals, written against **pytest-claude-code-evals**, a pytest plugin developed as its own public project. The plugin runs a real interactive Claude Code session in a terminal emulator, and uses Claude Code hooks to answer the agent's question dialogs, gate and log its tool calls, and mark the end of each turn. This repo pins it as a development dependency.

This repo's own LID walks run two **LLD probes** ([design](intent/lld-probes/lld-probes-design.md)), each a prompt file that a fresh subagent follows on one leaf LLD. The edge-case probe serves as LID's Phase 2 probe. A subagent that is given only the LLD traces every branch and boundary the design describes, reports the ones the design doesn't handle, and then tries to falsify the design's own claims. The decision-coverage check runs once the specs are drafted, and reports each row of the LLD's Decisions table that no EARS line reflects. Neither is shipped to consumers until its trial here keeps it; a kept probe moves into the `delivery-loop` skill.

The planned components, not yet designed:
- a commit-message and PR-description skill (a clear style and detail calibrated for review, not restating the diff), with commit linting as a cheap form check (Conventional Commits acceptable);
- path-scoped rule files for code authoring.

### Parallel sessions: tools per machine

A developer runs several agent sessions at once, often in one repo, each in its own git worktree. They need to see which sessions are waiting on them, and to create and remove worktrees without losing work or making conflicting changes. The tools for this (a session dashboard, a worktree manager, a warning about overlapping edits) serve every repo the developer works in, so each is installed once per machine, not pinned in each repo (tenet 11).

[The parallel-session prior-art note](prior-art/2026-11-18-parallel-session-and-worktree-management.md) left two candidate setups: Orca, a desktop app; and a blend of Claude Code's own agent view with Worktrunk, Clash and two small custom pieces. Orca also serves as a session and terminal manager, so it's tried first, with Clash filling its one gap that matters now; the blend is built only if Orca falls short. Until the trial settles, its setup lives in this repo and isn't shipped to consumers: the setup and check scripts are in `tools/parallel-sessions/`, and the working guide for each desktop tool is under `docs/wiki/`. Once it settles, a skill in the skills package takes over: it checks whether the chosen tools are installed, helps set them up well, and guides agents in using them in every repo.

### Outstanding work: the task backlog

Each repo keeps its outstanding work in a **backlog**: one Markdown file per **task**, in Backlog.md's file format, under `backlog/` unless the repo's Backlog.md config names another directory. The backlog is the repo's record of outstanding work. Work found anywhere (a session's loose ends, a prior-art verdict, a deferred spec) becomes a task instead of staying where it was found, so the backlog is complete enough to rank. GitHub issues stay the public way in: a task links the issue it came from, and the issue is closed when its tasks are done.

Backlog.md is adopted as a file format, not as a runtime. It keeps frontmatter keys it doesn't know when it rewrites a task, and that is the extension point: a few custom keys record who performs a task (the developer or an agent, and for an agent the weakest model class suited to it), its effort, blockers outside the backlog, how firm its deadline is, and until when it is deferred. Where several developers share a repo, Backlog.md's `assignee` says which of them are responsible for a task: the people who do a human task, or who supervise an agent's. Backlog.md's own terminal board and web view work over the same files. The **task tool** reads the backlog and never writes a task file. It lints the files, works out which tasks are ready, and ranks the ready ones separately for the developer and for agents, printing every term behind each score. Arithmetic over the tasks' recorded attributes produces the rank, never a model. Agents propose attributes. The developer's pins and ranking weights live in the **focus file**, which only the developer edits.

Work for another repo is drafted in this repo's **outbox**, `backlog/outbox/<repo>/`, and becomes a task when the developer delivers it to that repo, which assigns its ID and priority, or an issue in its tracker when that repo has no backlog. Nothing private lives in a public repo: the developer's private tasks, and drafts that can't be public, live in the backlog of a private coordination repo that applies the same template, found through a per-machine setting. Reading several repos' backlogs together is not yet designed.

The task tool and the rules agents follow when they pick up, record and finish work ship as a skill in the skills package, so every template that pins the package delivers them. Each template wires the skill into its consumers: a `tasks` task that runs the installed tool, the backlog lint in `check`, a pin of Backlog.md, and a starting Backlog.md config and focus file rendered once as repo-owned files.

### Knowledge base: pages and a docs site

Each repo keeps its documentation in `docs/` as a **knowledge base**: plain Markdown pages with YAML frontmatter and relative links, which people and agents read alike. Every page carries a `type`, naming what kind of page it is in terms of the question a reader brings, and a one-line `description`, so either reader can tell from a little what a page holds; `docs/` is then a bundle that Open Knowledge Format tools can read. People read it as a static site that mdBook builds, with Pagefind's search, Mermaid diagrams, and views of how pages link to each other that a preprocessor of this system's own, `mdbook-wayfinding`, writes at build time. Agents grep the Markdown. Each template renders the site's configuration and its checks into its consumers. The [`knowledge-base` sub-HLD](intent/knowledge-base/knowledge-base-design.md) holds the design.

## Glossary

- **APM:** an agent package manager. It installs skills, prompts and plugins from git repositories at pinned versions, resolves their dependencies, records them in a lock file, and deploys their files into each agent's directory (for Claude Code, `.claude/`).
- **Backlog:** a repo's outstanding work, kept as task files under `backlog/`.
- **Backlog.md:** a third-party task manager whose file format (one Markdown file per task, with YAML frontmatter) the backlog uses, and whose board and web view display it.
- **Checkpoint cadence:** when a session stops for the developer during a slice: at each LID design phase and at delivery, at three checkpoints, at delivery only, or not at all.
- **Cloud session:** a Claude Code session that runs on Anthropic's infrastructure from a fresh clone of the repo, for example one started at claude.ai/code.
- **copier:** a Python tool that renders a template repository into a project and later updates it, replaying the project's own edits.
- **Dependency sidecar:** a file `mise lock` writes beside `mise.lock` (under `.mise/locks/`) to pin the indirect dependencies of an npm- or Python-based tool. `mise.lock` records its digest.
- **Focus file:** `backlog/focus.yml`, the developer's pins and ranking weights. Agents read it and never edit it.
- **Knowledge base:** a repo's `docs/` folder of Markdown pages, each with a `type` and a `description` in its frontmatter, built into a static docs site.
- **Layer:** one template covering one concern (python, rust, documentation). A repo can apply several, each with its own answers file.
- **LID:** Linked-Intent Development, the spec process used here: HLD → LLDs → EARS specs → tests → code.
- **`lidc`:** a third-party CLI that checks LID's spec-to-test-to-code links.
- **mise:** a tool-version manager and task runner.
- **Named exception:** one relaxation of the strict baseline, written in a repo-owned file or as an inline suppression, scoped to the narrowest path, line or rule the tool allows.
- **Prior-art search:** a search for existing software, and for published research on approaches, that could do a job, cut its implementation work, or supply ideas, run before recommending that something be built.
- **Outbox:** `backlog/outbox/<repo>/`, task drafts for another repo, named by a slug until that repo accepts one and assigns its ID.
- **prek:** a fast git-hook runner, compatible with pre-commit.
- **Renovate:** a dependency-update bot. Here it runs as the hosted GitHub app and opens a pull request per update, which merges automatically once CI passes.
- **ruff:** a Python linter and formatter.
- **Rule file:** a Markdown instruction file under `.claude/rules/`, which Claude Code loads at launch unless its frontmatter scopes it to paths.
- **SessionStart hook:** a command, declared in a repo's committed Claude Code settings, that runs when a session starts, before the agent's first turn.
- **Strict baseline:** the template's default checks, set as strict as each tool allows (for example, every ruff rule minus a commented list of exclusions, and every ty rule at error level).
- **Task:** one unit of outstanding work, one file in a backlog, done by either the developer or an agent.
- **Task tool:** the script that lints a backlog, works out which tasks are ready and ranks them. It reads task files and never writes them.
- **ty:** a Python type checker (beta, so pinned exactly).

## Target Users

- **Developers who direct coding agents** across several repos, individually or as a team. They review designs and specs, and they commit each slice.
- **Coding agents** working in those repos, which need the rules and checks to be present and enforced without being told each session.
- **Teams evaluating the pattern.** It should be explainable and adoptable with mature open-source parts, without depending on anything specific to one person or organization.

## Goals

- A repo whose code passes the strict baseline, or whose existing violations are recorded as named exceptions, reaches the full baseline with one `copier copy`, a `mise lock` and a push, and passes CI on the first run. One-time onboarding also installs the lock-refresh GitHub App and adds its private key as a secret.
- A template or shared-config release reaches every consumer repo as an automatically merged update with no hand edits. A conflicting update means a file has the wrong owner or an answer is missing from the template.
- Every check runs in CI, and the fast ones also run at commit time.
- Each repo's named exceptions can be counted and paid down.
- Every release of a template, workflow or preset is exercised against a fixture consumer repo before it is tagged.

## Non-Goals

- **A configurable template product.** The templates encode one opinionated baseline. Options are added only when a consumer repo needs them, not to cover every possible preference.
- **Application scaffolding.** Templates add tooling to new or existing repos. They don't generate packages, CLIs or source layouts.
- **Supporting forges other than GitHub now.** Only GitHub is implemented. The design keeps forge-specific pieces isolated so that another forge (GitLab first) can be added later without restructuring; see Key Design Decisions.

## Tenets

Ordered: when two conflict, the higher one wins.

1. **Weigh license, maturity, active maintenance and fit for purpose.** Every tool choice accounts for all four. Fit for the task includes native support in the rest of the stack.
2. **Assemble before building.** For each part of the lifecycle, adopt or borrow the best existing piece, judged by depth of design and by evidence that it works. Build only the gaps, and build them small. Ideas taken from a piece are reimplemented or proposed upstream, rather than pulling in a whole framework for one mechanism.
3. **Reference over copy.** If a tool can pull shared config by a pinned reference, reference it, and copy only what can't be referenced.
4. **Strict by default, divergence named.** A repo starts at the strict baseline, and each relaxation is a named exception.
5. **Fast hooks, complete CI.** Commit-time hooks hold only checks fast enough not to interrupt work. CI runs everything.
6. **Automerge and fix forward.** Updates to tooling and templates merge automatically once CI passes. A bad release is undone by a new release, not prevented by holding updates for human review. The prerequisites are solid test coverage and rollback maturity. For this primarily local system, automerging and fixing forward is worth it. The tenet covers what repos pin and Renovate updates. A desktop tool installed per machine, which updates itself outside any repo, is outside it: such a tool is pinned and each upgrade vetted before it's taken.
7. **Self-contained skills over composed ones.** A skill carries the procedures it needs (for example, how to make a read-only scratch clone) rather than depending on other skills. A helper becomes a shared dependency only once several skills need it and it has proved stable.
8. **Portable skills by default, Claude Code features where they pay.**
9. **Committed instructions for what agents should know, hooks for live state.** Information that is the same every session (what exists, where it is, the rules for using it) goes in instruction files that load by default and that git review covers: the project's `AGENTS.md`, and rule files, such as those a template ships at a pinned version, that `AGENTS.md` points to. A skill that must run at a certain point gets such a rule, naming that point, and its description is only a fallback. A SessionStart hook reports only what can change between sessions, or supplies shipped guidance its session couldn't load at launch, and otherwise stays silent.
10. **Compute what can be derived; store only facts and rulings.** Values that follow from other recorded data (a task's readiness and rank, what it unblocks, a summary view) are computed when read, not written into files, so nothing drifts and no tool writes another tool's fields.
11. **Cross-repo tools per machine, repo tools per repo.** A tool whose work spans every repo a developer has (a session dashboard, a desktop app) is installed once per machine, and repos only check for it. A tool a repo's own checks run is pinned in that repo.

## System Design

```mermaid
flowchart TB
  subgraph AD["agentic_development (tagged)"]
    WF["check and lock-refresh<br/>workflows"]
    PS["Renovate preset"]
    SK["skills package"]
  end
  LID["LID skills<br/>(jszmajda/lid)"]
  subgraph CP["copier-python (tagged)"]
    T["template files, incl.<br/>apm.yml and lock file"]
  end
  subgraph R["consumer repo"]
    CFG["template-owned files,<br/>skills manifest and links"]
    DS["installed skills<br/>(gitignored)"]
    STUB["CI stubs"]
    RJ[".github/renovate.json"]
  end
  RN(("Renovate"))
  T -->|"pins #tag"| SK
  SK -->|"depends on #tag"| LID
  T -->|"copy, then update"| CFG
  CFG -->|"apm install --frozen"| DS
  STUB -->|"calls @tag"| WF
  RJ -->|"extends #tag"| PS
  RN -->|"one PR per update"| R
  RN -->|"apm bump PR"| CP
```

Renovate opens a separate pull request for each kind of update in a consumer repo:
- a template release (copier manager, which re-renders the template-owned files, including the template's skills manifest and lock file);
- a new tag of this repo's workflows (github-actions manager, in `ci.yml` and `lock-refresh.yml`) or preset (renovate-config manager, in `.github/renovate.json`);
- the tools pinned in the repo's own files, and the packages in the repo's own `apm.yml` if it has one.

A new tag of the skills package reaches consumers in two steps. Renovate's apm manager opens a PR in each template repo that bumps the pin and its lock file. The template release that follows then reaches consumers as a template update, and each consumer's next install deploys the new skills. A new LID tag takes the same path, except where the LID bump exception below holds it.

The CI stubs (`ci.yml` and `lock-refresh.yml`) and `.github/renovate.json` are rendered once by the template and then belong to the repo. Each template keeps its own files together in `.config/<template>/` (for example `.config/copier-python/`), and links to them from wherever a tool requires a file, so a repo's root stays nearly empty and a file's origin is visible from its path.

Components:

| Component | Lives in | Owns |
|---|---|---|
| CI workflows | this repo, `.github/workflows/` | The reusable check workflow each language layer's stub calls, what it requires a consumer repo to contain, the checks it runs, and its release tests against a fixture consumer. The reusable lock-refresh workflow that keeps a consumer's committed `mise.lock` current on Renovate's branches |
| Renovate presets | this repo | Shared Renovate behavior: automerge policy, the supply-chain delay, paths Renovate must not touch, the exception that holds LID minor and major bumps for a manual upgrade, and treating the lock-refresh App's commits as Renovate's own |
| copier-python | [copier-python](https://github.com/jmbowman/copier-python) (`../copier-python` locally), with its own design docs | The Python baseline files, their owners, and the template's own tests. Its pin of the skills package (which brings LID's skills), the manifest, lock file and skill links it renders into consumers, and the tasks and SessionStart hook that install the skills there. The template-owned links that load the skills' always-loaded rules from `.claude/rules/`, and the `checkpoint_cadence` question with the rule file it renders. Its wiring of the task tracker into consumers |
| Skills package | this repo, `skills/` (the repo root is the plugin) | The template-owned skills, released with this repo's tags, and their structure tests and evals. `evals/` also holds experiments, suites that test a question about agent behavior instead of a skill, by comparing cases that differ in one thing ([evals README](../evals/README.md#experiments)). Every skill's frontmatter uses only the Agent Skills fields, and its instructions work in any agent that reads them. Claude Code features (subagents, hooks, its extra frontmatter) are optional speed-ups in the instructions where possible, with the portability cost noted where not. Skill names are specific, because a consumer can't give its own skill the name of a template skill, and each matches the name of the LID design node that specifies it (`prior-art-search`, `session-wrap-up`, `task-tracker`). A script a skill ships passes the strict profile here, the only repo that lints it; vendored third-party code under a skill's `scripts/_vendor/` is the exception (see the task tracker design). The skills are the [prior-art search skill](intent/prior-art-search/prior-art-search-design.md), the [session wrap-up skill](intent/session-wrap-up/session-wrap-up-design.md), the [task tracker skill](intent/task-tracker/task-tracker-design.md), and the [`delivery-loop` skill](intent/delivery-process/delivery-loop/delivery-loop-design.md). A skill's always-loaded rule files sit in a `rules/` folder inside the skill's own directory, which repos load through a link from `.claude/rules/`: the `delivery-loop` skill's core, and the prior-art search skill's rule on when to run it. The Claude Code hooks a skill ships, declared in the plugin's `hooks/hooks.json`: the [subagent notes hooks](intent/subagent-notes/subagent-notes-design.md) |
| Interactive scenarios | this repo, `evals/<skill>/interactive/` | Each skill's multi-turn, interactive checks, written as pytest tests against pytest-claude-code-evals, and this repo's pin of that plugin. They aren't shipped to consumers |
| pytest-claude-code-evals | its own public repository, with its own design docs | The pytest plugin that drives an interactive Claude Code session for a test: typed turns, scripted answers to question dialogs, tool gating and logging, repo state at each stop, and the judge |
| Task tracker | this repo: the `task-tracker` skill in `skills/` ([design](intent/task-tracker/task-tracker-design.md)), and the `backlog/` this repo keeps; each template's wiring lives in that template's repo | The task file format and its custom keys, readiness, ranking, the lint rules, the focus file and outbox conventions, the task tool, and the rules agents follow for tasks. Each template renders into its consumers the `tasks` task, the lint in `check`, the Backlog.md pin and the repo-owned starting files |
| Parallel sessions | this repo: `tools/parallel-sessions/` ([design](intent/parallel-sessions/parallel-sessions-design.md)), and the per-tool guides in `docs/wiki/` | The trial setup for running parallel sessions: Orca's launcher, a verified installer and a settings check, and the Clash hook entry. Set up once per machine and not shipped to consumers; once the trial settles, a skill takes over |
| Knowledge base | this repo: the [`knowledge-base` sub-HLD](intent/knowledge-base/knowledge-base-design.md) and its leaves in `docs/intent/knowledge-base/`; `mdbook-wayfinding` in its own repository; each template's wiring in that template's repo | The page conventions (the required `type` and `description`, and the kinds), the docs site's book configuration, search, diagrams and checks, and the wayfinding views. Each template renders the book, its tool pins and its build, serve and check tasks into its consumers |
| LLD probes | this repo: `tools/lld-probes/` ([design](intent/lld-probes/lld-probes-design.md)), the working rule in `AGENTS.md` that runs them, and the rules for a *Probe* row in `docs/review-log/README.md` | The edge-case probe's method and report, the decision-coverage check's verdicts, when a LID walk in this repo runs each, and how their results are ruled on and logged. They aren't shipped to consumers |
| Process | this repo: the [`delivery-process` sub-HLD](intent/delivery-process/delivery-process-design.md) in `docs/intent/delivery-process/`, with a leaf design per mechanism beneath it, and the `delivery-loop` skill in `skills/` (the `delivery-loop` leaf written, the others planned; [decision](decisions/process-component.md)) | The development process around LID: the checkpoint cadences, review loops and triage, the review ledger and log, the gates and hooks with how Claude Code hooks reach consumer repos, and the test-evidence checks. It ships as the `delivery-loop` skill and its always-loaded core. This repo runs on the same skill, and its `AGENTS.md` keeps only the rules particular to it |

Copier never edits the repo-owned reference files after the first render, and Renovate never edits template-owned files (the shared preset excludes them), so two update mechanisms never touch the same line.

**Versioning.** This repo and each template repo are released by git tag, `vMAJOR.MINOR.PATCH`. That form parses as PEP 440, the default versioning for Renovate's copier manager. Consumers pin references to a tag. A change that consumers must react to (a new requirement the workflow places on a repo, a preset behavior change, a skill renamed or removed, a shipped rule file renamed, split or removed, or a skill's `rules/` folder renamed or removed) is a major version. A skill's first rule file isn't one, any more than a new skill is: until a template links it, the skill works from its description. A LID minor or major bump in the skills package is the exception, a minor version: every consumer must walk it, but its LID version check already enforces that. A LID patch bump asks nothing of consumers, so it is a patch version.

## Key Design Decisions

- **copier plus Renovate, with committed files.** Rendered config is committed, so it's present on GitHub and in every clone without a bootstrap step. Template updates arrive as their own PRs, whose diff shows the effective change, separate from code changes. copier's update replays local edits with a three-way merge, and Renovate's copier manager runs it on the hosted app and commits the result, flagging conflicts in the PR. *Alternatives rejected:*
  - gitignored files generated from Pkl `amends` modules: a custom config language, PRs that hide the effective change, and config missing until bootstrap;
  - a fetch script: each repo still needs hand edits when the template adds a file;
  - projen: needs Node, and its generated `.gitignore` can't be regenerated by hosted Renovate.
- **Copied and referenced pieces live in separate repositories.** A repo has one tag stream. If the template lived here, every skill release would open a no-op template PR in every consumer, and separate template layers would be impossible. *Precedent:* GitLab's infra team keeps its copier template and its shared Renovate presets and CI tasks in separate projects.
- **Templates are declarative.** No copier tasks, migrations or Jinja extensions. Each of those requires `--trust`, which Renovate passes only when its admin allows scripts, so a declarative template is what lets the hosted Renovate app run updates unattended. Template-specific build-vs-adopt reasoning lives in each template's own HLD.
- **Lock files are committed, and refreshed on update PRs.** Consumers commit `mise.lock` and its dependency sidecars, so indirect dependencies change only through a PR that CI tests, and CI installs with `--locked` (mise-action does this whenever a lock file exists). Renovate's mise manager normally refreshes the lock for the pins it bumps. Template releases arrive through the copier manager, which doesn't, and the hosted app can't run `mise lock` as a post-upgrade task (its allowlist is `git add --all`, `git reset` and `pwd`). So a reusable lock-refresh workflow runs on Renovate's template-update PRs (those that change a copier answers file), runs `mise lock`, and pushes the result with a GitHub App installation token, because a push made with the workflow's own `GITHUB_TOKEN` doesn't start a new CI run. The workflow runs `mise lock` in mise's safe mode and mints the token only for the push, so new template config never runs next to a write token. The shared preset lists the App's commit author in Renovate's `gitIgnoredAuthors`: otherwise Renovate treats the PR as edited by someone else and stops updating or rebasing it. When Renovate rebases, it drops the lock commit and the workflow runs again; with nothing to change, it pushes nothing. The App's client ID isn't sensitive, so the template renders it into the stub from a copier answer. Each consumer holds only the App's private key, as a repository secret added at onboarding. The secret's name is a stable interface, and renaming it is a major version. Per-repo secrets are copies, a deliberate exception to *Reference over copy*. *Alternatives:* no committed lock files, or unlocked installs in CI (both let indirect dependencies change silently); self-hosted Renovate allowed to run `mise lock` (replaces the hosted app); a fine-grained personal access token (expires, and its commits look like the developer's); one repo that holds the App key and makes commits for the others (fewer secrets, but a server repo and more moving parts; a later option if per-repo secrets become a burden).
- **CI stubs pass no inputs.** A consumer's `ci.yml` stub only calls the reusable workflow, and the lock-refresh stub passes only the lock-refresh App's client ID and private key. The workflow takes everything it needs from files the template maintains in the repo (pinned tool versions and the `check` task), so a change in what CI runs travels through a template update, and stubs never need a hand edit. *Alternatives:* stubs that pass inputs (a breaking input change means hand-editing every stub); a template-owned stub whose tag copier renders (this ties the workflow's version to the template's, and Renovate's github-actions manager must be told to skip the file).
- **Forge-specific pieces are isolated.** Only these things depend on GitHub:
  - the CI definitions (this repo's reusable workflows, and the stubs that call them);
  - the GitHub App that pushes refreshed lock files;
  - the forge prefix in the preset reference (`github>`);
  - repository URLs;
  - the repo settings that platform automerge needs (applied at onboarding);
  - the task tool's built-in lookup of blockers on GitHub issues and pull requests (`gh:` references, looked up with the `gh` CLI). Blockers in another forge or tracker use a reference scheme the repo declares, answered by a back end each machine names, so they need no change to the tool.

  Everything else is forge-neutral. The checks are mise tasks, the preset's policy is plain Renovate config, and the template files don't mention a forge. Each template asks a `forge` question (only `github` for now) that selects which CI stub and preset reference to render. Adding GitLab means a GitLab CI component in this repo that runs the same `mise run check`, a `gitlab` answer, and `gitlab>` references. No existing file changes owner.
- **Template skills are pinned by the template and installed from its lock file.** Each template pins the skills package in its own `apm.yml` in `.config/<template>/`, with `targets: [claude]`. The package lists LID's `linked-intent-dev` plugin as a dependency in this repo's root `apm.yml`, so APM installs LID's skills with it, and every template and consumer runs the LID version this repo pins. That root manifest is both this repo's own and the package's dependency list: LID stays under `dependencies` (APM doesn't install a package's `devDependencies`), and anything added there reaches every consumer. Renovate's apm manager bumps the pin and its lock file in the template repo, and copier renders the manifest and lock file into consumers as template-owned files. `apm install --frozen` in that directory deploys the skills to `.config/<template>/.claude/skills/` (APM deploys under `.claude/skills/` beside its manifest; from 0.37 it installs a Claude Code plugin, as LID's and this package are, whole as a native plugin instead, so each template keeps the skills loose through its own APM pin or the form of its manifest, as this repo does by holding APM below 0.37: see the [repo-setup LLD](intent/repo-setup/repo-setup-design.md)), which the template gitignores. A skill's whole directory deploys, so the always-loaded rules a skill ships arrive with it, and a template-owned link loads them (below). Delivering the pins through the template gives each consumer a single update channel for its baseline, and the hosted Renovate app has to run `apm install` only in template repos and this one. A skill update reaches consumers one template release after the package is tagged.

  The skills are installed wherever something reads them:
  - **locally,** by the `setup` task, re-run after a template update that changes the lock file;
  - **in cloud sessions,** by a committed SessionStart hook that installs mise and the pinned tools (`apm` among them) and then the skills;
  - **in CI,** by an install task that the checks reading skills depend on, so `mise run check` installs them in CI and locally alike, and the stubs and the shared check workflow stay unchanged.

  The lock file pins each package's commit and each deployed file's hash, so every install is reproducible. A frozen install fetches by git alone and needs no GitHub API access (tested with APM 0.33.0 from an empty cache, behind a proxy refusing `api.github.com`). The cost is that a session or CI run without network access to GitHub has no packaged skills, and a fresh clone's skill links point nowhere until the first install. *Alternatives:*
  - deployed skill files committed to each consumer (a copy of another repo's files in every consumer and in every update diff, as committing `node_modules` would be, in exchange for needing no install step);
  - each template pinning LID beside the package (a second LID pin to keep in step with this repo's, and a held Renovate PR in each template repo for every LID minor or major release);
  - each consumer pins the packages in its own `apm.yml` (a second update channel per repo, and `apm install` on the hosted app in every consumer);
  - a plugin marketplace declared in the repo's settings (cloud sessions don't install those plugins);
  - for LID, its vendored workflow doc (gives a harness the workflow text, but not `/update-lid` or `/lid-coach`).

  The package uses the Claude Code plugin layout with this repo's root as the plugin: `.claude-plugin/plugin.json` at the root and the skills in a top-level `skills/` directory. APM installs that layout by repository and tag, and the layout lets `claude plugin validate` and `claude plugin eval` run on the package and a developer load it as a local plugin.

  Every repo lays out its skills the same way:
  - **`.claude/skills/` and `.agents/skills/`** are both real directories, one entry per skill. Claude Code reads only the first; other agents read the second, the cross-tool convention (the Agent Skills spec defines the skill format but no location). Each entry is a committed link, or, for a skill the repo deploys with its own `apm.yml`, what the install makes: the files in the first, a link to them in the second.
  - **Template skills** each get a template-owned link from both directories to `../../.config/<template>/.claude/skills/<name>`.
  - **A skill developed in the repo** lives in the repo's own `skills/<name>/`, linked from `.claude/skills/<name>` and `.agents/skills/<name>`. Its source stays outside `.claude/`, which some sandboxes block agents from editing. A skill meant only for other agents gets only the second link.
  - **A skill the repo deploys with its own `apm.yml`** is installed into `.claude/skills/<name>/` and gitignored there. In a repo that wants other agents to see it, the task that installs the skills also links `.agents/skills/<name>` to it, and that link is gitignored too. A committed link would point outside the commit, and APM (seen in 0.36.1 and 0.39.4) refuses to install a package that holds one.
  - **`.claude/rules/<name>`** is, for each template skill that ships always-loaded rules, a template-owned directory link to `../../.config/<template>/.claude/skills/<name>/rules`, so Claude Code loads them at launch. In this repo it links to `skills/<name>/rules`. Two skills ship rules: `delivery-loop` (its core) and `prior-art-search` (when to run it). Other agents find the rules through a line in the repo's `AGENTS.md`, added once at onboarding, that names `.claude/rules/` as where shipped rule sets load.

  Separate directories let a repo keep a skill for other agents only, and the template's skills sit beside a repo's own as links of the same shape, under a directory that names their origin. APM deploys only to its `claude` target: it deploys by copying, so a second target would install a second copy of every skill, and it refuses to deploy over a link. Frontmatter limited to the Agent Skills fields (tenet 8) is also what claude.ai skill uploads accept, so a person can enable a skill on their claude.ai account for repos that have no template.

  APM doesn't create the links, and copier can't render one link per entry of a list, so a package release that adds, renames or removes a skill needs a matching hand edit to each template's links, on the Renovate PR that bumps the pin; the template's tests fail that PR until the links match. Copier's update never deletes a symlink, so a removed or renamed skill leaves dangling links in consumers, and a `skill-links` check in each consumer's `check` fails the update PR until a person deletes them.
- **Claude Code hooks ship in the plugin; delivery to consumers is decided by the process component's gates-and-hooks leaf.** A skill's hook scripts live in the skill's own directory (tenet 7), and the plugin's `hooks/hooks.json` declares them, so they run wherever the package is loaded as a Claude Code plugin. This repo also registers them in its own `.claude/settings.json`. Consumers that install the package with APM don't get them: APM merges a package's hooks into the `.claude/settings.json` beside its manifest, which for a consumer is `.config/<template>/`, where Claude Code doesn't look. A skill whose hooks are missing says so and gives install steps, and still works without them (tenet 8). Commit gates face the same delivery question, so the gates-and-hooks leaf settles it for both, keeping every step and check of the result working where a repo's own hooks can't be installed (Process guardrails). *Alternatives:*
  - the template renders the hook entries into each consumer's `.claude/settings.json` (automatic everywhere, cloud sessions included; but the file is then shared between the template and the repo's own hooks, so updates can conflict, and every change to a hook entry needs a template release);
  - APM's own hook integration (needs the package deployed at the repo root, which reverses the decision above to keep a template's files in `.config/<template>/`).
- **Process guidance ships as one skill with an always-loaded core, linked like the skill.** The `delivery-loop` skill keeps its core, a folder of rule files, in its own directory (tenet 7). `apm install --frozen` deploys it with the skill at the version the lock file pins, and each repo loads it through the one directory link under `.claude/rules/` (see the skills layout above). This repo links to the skill's source, so it runs on the guidance it ships with no second copy. The rules that must hold everywhere load by themselves, since optional skills often go unloaded, while each step's procedure loads at its step through a named trigger in the core, which keeps the always-loaded part to a page. A guidance release is an ordinary skills package release: the link's path doesn't change, and a rule file added in a release needs no template change.

  Locally the core loads at launch after `setup`, with no hook involved. A fresh cloud container gets the link's target from the SessionStart hook that installs the skills, and the core then loads from disk, at the first prompt and after `/clear` or compaction (Claude Code 2.1.345), so the hook doesn't print it. Where repo hooks don't run (a project's cloud threads, multi-repository sessions) the core is absent, as the template skills are. The template's `skills` task must not remove the core's target while a session may read it. Two outcomes would send this route back to the developer, with the committed-and-synced alternative below as the likely answer: a dangling rule link that warns, fails or prompts in a local session (it dangles in every clone before `setup`), and project threads coming into use before template skills reach them ([decision](decisions/process-component.md#open-questions)).

  A repo that keeps its own form of one shared rule lists that rule's file in `claudeMdExcludes` in its own `.claude/settings.json`, and writes its own form in its own instructions. Claude Code defines no precedence between instruction files, so an override must remove the shared rule from what loads rather than contradict it. Rule file names are therefore an interface: renaming, splitting or removing one is a major version (Versioning), and each template's link check fails on an exclusion that matches no file, so a rename stops in CI in exactly the consumers that override the rule. *Alternatives:*
  - a skill per step (each must be chosen at its step, and the steps share the ledger and the briefs' conventions);
  - all the process rules in one always-loaded file (every session carries every step's detail, and the mechanics have no home);
  - the core committed in each template, synced from the skills package by a step on Renovate's branches (it would also load in a project's cloud threads, but needs a workflow in each template repo holding the GitHub App's key, and a generated copy in each template);
  - the core authored in each template (a second copy kept by hand for this repo);
  - APM deploying the core to each consumer's `.claude/rules/` and a step committing it (runs in every consumer on every update), or compiling it into `AGENTS.md` (a manifest stub, a compile step and a staleness check in every consumer, and no way to drop one rule);
  - copier switches around overridable rules (the source becomes a template file this repo can't load as it is, and a renamed switch silently reverts consumers), or a link per rule dropped by a switch (`copier update` never deletes a symlink, so the old link stays).
- **A skill that must run at a certain point ships a rule that names the point.** An agent often passes over a skill it knows only by its description: in evals on 2026-12-22, the prior-art search skill never ran for a request that asked for a quick pass only, and studies of agent skills report the same ([prior-art note](prior-art/2026-12-06-shared-guidance-delivery.md#papers)). So where an agent has to notice by itself that the point has come, the skill holds a rule file in a `rules/` folder of its own, a directive naming the point and the skill, which repos load as they load the `delivery-loop` skill's core. The description still says when to run the skill, for an agent or a session that doesn't load the rule. Of the other skills, the session wrap-up has no rule, since it runs when the developer asks for it. Nor has the task tracker: the point an agent can miss is work left outstanding, which the `delivery-loop` skill's core covers in its backlog rule, naming the tracker, and at the others (starting, editing or finishing a task) the request itself is about a task. A repo that has the tracker without the core relies on the tracker's description. *Alternatives:*
  - every skill's trigger in the `delivery-loop` core (a change to one skill's trigger is then a change to another skill, a repo without `delivery-loop` has no triggers, and the core outgrows its page);
  - better descriptions alone (loading stays the agent's choice, and a description is capped at 1,024 characters);
  - a rule for every skill (each costs reading in every session, for skills whose moment the request itself names).
- **The interactive eval harness is its own project.** pytest-claude-code-evals is generic: it tests any Claude Code plugin or skill, not this repo's skills in particular, and a search for an existing tool that scripts answers to Claude Code's question dialogs across several turns found none ([prior-art note](prior-art/2026-11-03-interactive-skill-evals.md)). As its own repository it has its own releases and design docs, other plugin authors can use it, and this repo depends on it by a pinned version (tenet 3) instead of carrying a framework inside its skills package. *Alternatives:*
  - build it in this repo and split it out once stable (less setup now, but the split moves code, history and design docs later, and other authors can't use it meanwhile);
  - contribute it to [pytest-skillcheck](https://github.com/wiltaylor/pytest-skillcheck), the nearest pytest plugin (it runs each answer as a fresh `claude -p` resume with permissions skipped, so a gated, dialog-answering session would work against its design).
- **Tasks are files in Backlog.md's format, read by a small tool that ships as a skill.** Agents can grep the whole backlog offline, a person gets Backlog.md's board and web view, and the custom keys need no fork because Backlog.md keeps keys it doesn't know. The developer's rulings on ranking sit in a file only the developer edits, so protecting them is a path rule rather than a checker that compares protected fields across commits. The evidence is in the prior-art notes on [task management](prior-art/2026-11-12-task-management-for-humans-and-agents.md) and [cross-repo coordination](prior-art/2026-11-16-cross-repo-task-coordination.md). *Alternatives rejected:*
  - building on pm-cli (it keeps decisions out of the agent queue and records which model made each change, but needs as many custom pieces, has no board, stores tasks in a format that doesn't render as Markdown, and has one maintainer);
  - beads (a Dolt database as the store, and side effects from its `init`);
  - claude-task-master (a Commons Clause license);
  - GitHub Issues as the record (agents can't grep it offline, and nothing protects the developer's rulings);
  - shipping the task tool as its own package pinned by each template (a third release stream for a small script, and the agents' rules would still need a skill);
  - a copy of the tool owned by each template (every template layer would carry the same file, against tenet 3).
- **Parallel-session tooling stays unshipped until its trial settles.** The trial may drop either candidate setup, and each is tied to particular desktop tools and their settings, so shipping it now would give every consumer a release to install and another to remove. Holding it in `tools/parallel-sessions/` keeps the cost of a wrong pick to this repo. *Alternatives:*
  - a skill in the skills package from the start (every repo gets the setup at once, but carries trial-stage, tool-specific content, and needs hook delivery to consumers, which the gates-and-hooks leaf hasn't settled);
  - building it as part of the process component's gates-and-hooks leaf (Clash's entry is a hook, but the launcher, installer and settings check aren't, and it would pull that component's open delivery question into a trial).
- **Conflicts never automerge.** Renovate reports a conflicted copier update as an artifact error, which blocks automerge. A conflict-marker check in each repo's `check` task is a second guard, which also covers updates run by hand.
- **LID minor and major bumps are the one exception to automerge.** A project's `## LID` block records, as `- Version:`, the LID conventions its design docs follow. LID compares versions by major.minor, and a patch release asks nothing of a project. Moving a project to a new minor or major version needs a `/update-lid` walk of its design docs, which the bump PR can't do. Two guards hold such a bump until a person has walked it:
  - the shared preset holds Renovate's apm PRs that change LID's minor or major version in any repo whose own `apm.yml` pins it, this one included;
  - every repo's `check` fails while the major.minor of the `- Version:` in its instruction file's `## LID` block differs from the major.minor of the LID version its lock file pins. This catches the bump that reaches a consumer inside a template update, which the copier manager otherwise automerges. A person runs `/update-lid` on the update's branch and pushes the result, and the PR then merges as usual.

  LID patch bumps pass both guards and automerge like any other update.

  A minor or major LID release therefore reaches consumers in three steps: the held LID PR here, walked and merged; a tag of this repo, whose package bump in each template repo automerges with LID inside it (a template's own docs follow its root `apm.yml`, not its template's); and the template release, held in each consumer by its check until walked.

  *Alternatives:* each consumer pins LID in its own `apm.yml`, so the preset's hold covers it (a second update channel per repo, for one package); holding template updates that change the LID pin (Renovate sees only the template's version, so a check would have to detect the change, which the version check already does).
- **Public repositories.** A public repo can call only public reusable workflows, and a private repo can call a private repo's workflows only after an access policy is set ([GitHub reference](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations)). Public tooling repos remove that constraint for every consumer, and their content is configuration with no personal data.
- **LID for every component and every consumer.** Full mode, on LID 1.4's conventions. The `lidc check` coherence gate blocks in commit-time hooks and in CI, a deliberate departure from LID's soft block, so local and CI checks enforce the same coherence.
- **Review waves run until triage accepts nothing worth fixing.** Each wave sends fresh reviewers over the whole change, and a separate triage agent decides whether its findings are worth fixing and another wave; the loop escalates to the developer when it runs long. Later waves on the whole change find defects that earlier ones missed, which a diff-scoped, capped rule would never look for ([decision](decisions/review-wave-stopping.md)).
- **A repo's developer chooses its checkpoint cadence; this repo stops at three checkpoints.** The cadences are a stop at every LID design phase with a review loop standing in at the tests and code stops (the default), three checkpoints, and two experiments for greenfield repos, delivery only and none, each applying only where the developer names it (Process guardrails). The experiments test how fast and how well agents build with the process alone; repos that matter more keep a cadence with checkpoints until the experiments' records say otherwise, and each delivery's *Checkpoint* row in the review log names its cadence so the cadences can be compared. At three checkpoints, a session stops at intake: its questions about intent and context, before it drafts anything. Intent: the HLD, LLD and spec changes together, after the edge audit and a review loop. Delivery: the tests and code, after their review loop. Between checkpoints it takes the recommended answer to each question it would have asked, spec forks included, and logs it for the developer to overturn at the next checkpoint; only a hard-to-undo action, or a question with no defensible default, stops it sooner. Most of a slice's delivery time is a session waiting for an answer the developer nearly always gives as recommended, and three predictable waits keep the two rulings only the developer can make: what to build, and whether it was built ([decision](decisions/checkpoint-cadence.md)).
- **Tests first means independent tests with checked properties, not a policed order.** Checks of the result prove that each added test failed on the base tree, that the green survives a re-run with only the source changes, and that tests citing a spec ran and passed. For slices that add tests and code, a testable design per EARS ID comes first, then a test agent and an implementation agent work in parallel without seeing each other's output; other slices keep failing tests first as a prose default. Independence from the implementation is what the evidence shows catching faults, while order alone has a small effect, and the parallel split shortens a slice's delivery. The variant is used on real slices with a keep-or-drop rule written in advance, rather than after a formal trial ([decision](decisions/test-first.md)).
- **The process is enforced by protected state and checks of the result, not a phase state machine.** Hooks record state into paths the sandbox and permission rules keep the agent from writing, and give feedback without blocking phase transitions; the gates are checks of each step's result at commit time and in CI, which hold in every session, cloud included. Enforcing order has shown no gain worth its cost, and models now follow complex instructions better. A thin state layer is reconsidered only if the review ledger shows skipped steps the result checks missed ([decision](decisions/enforcement-model.md)).
- **Sandbox and permission settings use all three tiers.** Managed settings hold the keys the protection depends on, user settings mirror them, and the repo and template carry the portable parts and a check that reports when the sandbox is off. Each key goes where tests show it is honoured, so an undocumented limit at one tier doesn't strand it ([decision](decisions/settings-tiers.md)).
- **The developer makes every commit until the checks behind agent commits have run.** Agents move to committing on work branches, with messages sealed from the developer's own prompt, only by the developer's ruling once the test-property checks and the review ledger have run on several slices ([decision](decisions/commit-autonomy.md)).

**The tooling repos' own checks.** This repo isn't a template consumer yet. It has its own hand-written CI workflow, which runs `mise run check` from a root `mise.toml`, with the same strict profile and blocking `lidc` gate that consumers get. Its Renovate config extends the shared preset through an unpinned `local>` reference, so this repo always runs the preset on its own default branch. The shared check workflow isn't used here, because it requires `check` to come from `.config/mise/conf.d/`, which is reserved for template links and ignored by the preset. Its own skills setup, LID pin and cloud-session hook are designed in [this repo's setup](intent/repo-setup/repo-setup-design.md). This changes once the template applies itself to its own repo.

## Success Metrics

- **Zero hand edits per release.** *Falsified by* more than 1 in 10 template, workflow, preset or skills update PRs needing a hand edit to merge. Five kinds of PR need one by design and don't count:
  - a LID minor or major bump, which waits for a `/update-lid` walk;
  - a skills package release that adds, renames or removes a skill, whose template PR needs its links edited;
  - the template update that carries a removed or renamed skill, or a skill without its former `rules/` folder, whose dangling links a person deletes;
  - a skills package release that adds, renames or removes a skill's `rules/` folder, whose template PR needs that folder's link edited;
  - the template update that carries a renamed, split or removed rule file or a renamed or removed `rules/` folder, in a consumer whose `claudeMdExcludes` names the old path, which a person edits.
- **First-run green:** a newly templated repo passes CI on its first push.
- **Shrinking divergence:** each repo's count of named exceptions goes down over time and never rises without a recorded reason.
- **Fast hooks:** commit-time checks finish in under 10 seconds on a typical slice.

## References

- [copier](https://copier.readthedocs.io); [Renovate copier manager](https://docs.renovatebot.com/modules/manager/copier/); [GitHub reusable workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations); [Renovate shareable presets](https://docs.renovatebot.com/config-presets/).
- [LID](https://github.com/jszmajda/lid) 1.4; [lid-tooling](https://github.com/EtaCassiopeia/lid-tooling) (`lidc`).
- Precedent: [GitLab common-template-copier](https://gitlab.com/gitlab-com/gl-infra/common-template-copier).
- Component: [copier-python](https://github.com/jmbowman/copier-python).
- Skills: [Agent Skills specification](https://agentskills.io/specification); Claude Code [skills](https://code.claude.com/docs/en/skills), [plugin manifest](https://code.claude.com/docs/en/plugins-reference) and [cloud sessions: what carries over](https://code.claude.com/docs/en/cloud-environments#what-carries-over-from-your-setup) (committed `.claude/skills/` loads; plugins declared in settings don't install); [APM](https://github.com/microsoft/apm) v0.33.0, verified in source: it installs a package whose root has `.claude-plugin/plugin.json` and `skills/` (`src/apm_cli/models/format_detection.py`), deploys skills by copying, and refuses a skill destination that is a link (`src/apm_cli/integration/skill_integrator.py:338`). Claude Code [hooks](https://code.claude.com/docs/en/hooks) (a SessionStart hook's `reloadSkills` output makes skills it installs available in the same session).
