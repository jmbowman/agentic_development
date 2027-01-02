# Prior art: delivering shared agent process guidance to many repos (2026-12-06)

- **Effort:** full method, because the mechanism is one every consumer repo adopts, and changing it later means changing every repo built from the templates.
- **Already known:** the developer knew of no candidate and had dismissed none. Earlier notes and decisions here already record:
  - APM delivers the shared skills ([HLD](../high-level-design.md), "Referenced");
  - LID's `/update-lid` directive block is in use in this repo;
  - [doctrine](2026-11-13-doctrine.md)'s installer, which writes `CLAUDE.md` and `AGENTS.md`, is classified borrow ideas;
  - [the agent-reference-clones note](2026-11-06-agent-reference-clones.md) keeps a markered listing in `AGENTS.md` current with a task script and a CI check;
  - [the settings-tiers decision](../decisions/settings-tiers.md) holds managed settings for keys no session may loosen.

  The process frameworks in [the process note](2026-11-09-agentic-development-process.md) were classified there for their process content, not for how their guidance reaches a repo, so this search classifies them again.

## Need and criteria

Shared development-process guidance (how an agent plans a change, reviews it, records decisions, tracks tasks and hands work back) is written once and must reach many consumer repos. Those repos are rendered from copier templates, get skills from an APM package at a pinned version, and get updates as Renovate pull requests. In every consumer repo, agents must follow the guidance by default in every session, local and cloud, without depending on the agent choosing to load a skill, while each repo keeps and edits its own instructions.

| Requirement as stated | Goal or means | Underlying need |
|---|---|---|
| Authored once | goal | one source of truth; no hand-kept copies per repo |
| Reaches many repos by version, through a template or a package | means | consumers pin a version and receive updates as automated, reviewable changes |
| Used by agents by default, not relying on a skill triggering itself | goal | the guidance, or a pointer that reliably loads it, is in the agent's context at session start |
| Coexists with each repo's own instructions | goal | repo-owned rules stay editable; shared updates neither overwrite nor conflict with them; which wins is clear |
| Works in cloud sessions | goal | works from a fresh clone with no per-machine setup |

**Common uses** (the developer's):
1. A repo just rendered from the template: an agent's first session, local or cloud, follows the shared guidance without being told to load a skill.
2. A new guidance version reaches every consumer through the automated update path, with no hand edits to each repo's instruction file.
3. A consumer keeps its own instruction-file rules, and overrides some shared ones, without a shared update clobbering them or conflicting.

**Hard criteria:**
- **H1, license.** OSI-approved and usable as a development tool in and beside an Apache-2.0 repo. Anything whose files are copied into consumer repos must be permissive. Claude Code itself is proprietary ("All rights reserved", Commercial Terms); it is the agent being targeted, not a candidate, so its native features are judged on the other criteria.
- **H2, single source and versioned distribution.** One source reaches many repos at a pinned version, with an update path.
- **H3, default presence in Claude Code.** The guidance is in context by default in local sessions and in cloud sessions started from a fresh clone. The developer made Claude Code the hard target and other agents a preference.
- **H4, coexistence.** The repo's own instructions keep working and survive shared updates without hand merging.

**Preferences:**
- **P1:** reaches other agents (Codex, Copilot, Cursor and other `AGENTS.md` readers).
- **P2:** fits the stack (copier, Renovate, APM, mise), Renovate updates included.
- **P3:** a small always-loaded footprint.
- **P4:** maintenance and ownership.
- **P5:** maturity.
- **P6:** no runtime beyond the stack's.

## Verdict

**Blend:**
- **[copier](https://github.com/copier-org/copier) delivers.** Each template renders a template-owned, committed rule file for Claude Code to load at launch, under `.claude/rules/`, or kept in `.config/<template>/` and linked from there.
- **The skills package is the source.** The guidance text is authored in this repo's skills package, beside the skills it names, as a template source file (Jinja), so that its override switches (below) travel with it.
- **A medium custom piece in each template repo keeps the template's copy equal to the pinned package.** It has three parts:
  - a step on the template repo's Renovate apm branches reads the guidance source from the skills package at the commit the template's lock file resolves;
  - it commits that file unchanged into the template, the way this repo's lock-refresh workflow commits `mise.lock`, so the bump PR needs no hand edit, except when a release adds or renames a switch (below);
  - a test in the template's own suite fails when the two copies differ, or when the file uses a switch the template's `copier.yml` doesn't declare.

  Reading the file at the locked commit sidesteps an unsettled gap in APM: whether a `.apm/instructions/` folder in this repo's package reaches consumers' `apm_modules/` at all (see Gaps and routes). The piece is built apart from copier because templates here are declarative, with no copier tasks, migrations or Jinja extensions, so that the hosted Renovate app can run updates unattended (HLD, Key Design Decisions, "Templates are declarative"). It is built apart from APM because the APM route puts an install-and-commit step in every consumer (Gap comparison); the piece does its work once, in the template repo.

**The strongest alternative, APM install to `.claude/rules/`, is not close.** It needs no custom piece in the template repos, but its established costs outweigh the blend's:
- **Work in every consumer, the deciding cost.** Each consumer's update branch must install APM, run it on newly delivered template config (kept apart from the write token) and commit the rules. That is an exception to the HLD's "installed, not committed", and a new step in lock-refresh, which today installs no tools and runs only `mise lock`.
- **A new repo needs an onboarding step for common use 1.** The install-and-commit step runs only on Renovate PRs (`lock-refresh.yml:22-24`), so a freshly rendered repo has no committed rules until its first template update, unless onboarding adds a hand `apm install` and commit. Until then, sessions that run no repo hooks lack the guidance.
- **Per-repo overrides add hand work.** One committed link per rule, each dropped by a copier switch; turning an override on in an existing repo leaves a link a person must delete.

Open preconditions, left to AD-372 if it weighs this route:
- whether the package's instruction folder survives install (the unread package-type question; the verified fallback is listing each rule as its own single-file dependency);
- whether copier's `_exclude` drops a preserved link.

The detail is in Gaps and routes and the Gap comparison; the build questions are notes on AD-372.

**Why the text is authored in the skills package, not in the template.** The guidance names skills and their procedures, which change in the skills package. Authored in the template, each such change becomes a second commit in each template repo, kept in step with a skills bump by hand: two repos, and two PRs, per change. Authoring it in the template needs no custom piece at all, so AD-372 can take that cheaper route and accept the second commit per guidance change.

How the blend meets the need:
- **New repos and cloud:** the rule file is committed, so every clone has it, including fresh cloud clones and a project's cloud threads.
- **Multi-repository cloud sessions:** these start in the directory above the clones (settings.md 348), and the docs say nested `.claude/rules/` and subdirectory instruction files load on demand (memory.md 148, 192). Read together, a template's rule file would then load only when the agent works in that repo. This is an inference from the docs; no page states it, and it holds for every candidate that writes files at a repo's root.
- **Compaction and subagents:** the docs say unscoped rules are re-injected from disk after compaction, and that subagents load project rules, except the Explore, Plan and web-fetch agents and any with `omitClaudeMd`. Guidance a process needs inside those subagents still goes in their briefs.
- **Coexistence:** it is a separate file from the repo-owned `CLAUDE.md`, `AGENTS.md` and other rule files, so neither copier nor Renovate ever edits the repo's own instructions. That includes the block LID's `/update-lid` writes.
- **Updates:** they arrive as the existing Renovate copier PRs.

**Overriding one shared rule (common use 3).** This is read as a switch the template offers. The condition is written in the guidance source in the skills package, and the matching copier question in the template's `copier.yml`. The sync copies the source unchanged and its test compares sources, so switches and sync work together, and copier renders each consumer's file from its answers.
- Each switch is small, and a change to the developer's own repos; the route is **extend**.
- The cost is a coupling between the package and each template's question names. A guidance release that adds or renames a switch fails the template's own test on its Renovate PR until someone edits that template's `copier.yml` by hand. So "no hand edit" holds only for releases that don't touch switches. Authoring the text in the template avoids the coupling.
- A switch's name is a stable interface. copier reuses each consumer's answers by question name ([copier docs](https://github.com/copier-org/copier/blob/master/docs/updating.md), "Updating a project", reusing previous answers). The remedy it documents for a renamed question is a migration, which declarative templates don't allow. So renaming or removing a switch silently returns every consumer that set it to the shared rule on an unattended update, with no check failing. Renames are therefore avoided, or shipped as a breaking release with a note to consumers. This is inferred from copier's docs, not tested.
- An override the template doesn't offer is a hand edit to the template-owned file. `copier update` replays it; the HLD calls that a last resort, and it conflicts when that rule changes upstream.
- A prose override in a repo's own file has no defined precedence in Claude Code.

Reading "overrides some shared ones" as any rule, overridden deterministically on the repo's initiative, would favour the generators over the blend. [ai-rulez](https://github.com/Goldziher/ai-rulez), [rulesync](https://github.com/dyoshikawa/rulesync), [AgentsMesh](https://github.com/sampleXbro/agentsmesh) and [harnesspm](https://github.com/tenphi/harnesspm) each let a repo's own rule replace a shared one of the same name, so that ground alone picks none of them over the others.

**What goes in the always-loaded file is for AD-372 to settle; the papers point both ways (Papers).**
- Rules that load by themselves are used, and skills an agent must choose to load often aren't. A file that points to skills therefore works only for the parts written as directives at a named step.
- Following always-loaded instructions costs inference, and the studies found no effect of file length.
- A pointer can also reach nothing. Template skills are installed, not committed: links into a gitignored `.config/<template>/`, filled in cloud sessions by the SessionStart hook (HLD, "Referenced"). Neither a project's cloud threads nor multi-repository sessions run repo hooks (claude-projects.md 385; settings.md 348), so in both the skills it points to are absent. In a project's cloud threads the committed rule file still loads (claude-projects.md 381). In multi-repository sessions the rule file itself likely loads only on demand (see "Multi-repository cloud sessions" above). The HLD doesn't say this yet (task AD-437).

**A conflict with HLD tenet 9 for AD-372 to rule on.** [Tenet 9](../high-level-design.md) puts information that is the same every session in the project's `AGENTS.md`, where every agent reads it. The blend instead puts the shared text where only Claude Code loads it, and leaves the repo-owned `AGENTS.md` to the repo; tenet 8 lets Claude Code features in where they pay. The ruling has two choices:
- **Amend tenet 9 for template-shipped process guidance.** Claude Code loads it by default; other agents get at most a pointer line in the repo-owned `AGENTS.md`.
- **Hold tenet 9 for all agents.** The text must then sit inside each repo's `AGENTS.md`. Within the stack, the base for that is APM compile with a managed section (see Gap comparison).
  - Its compile and staleness steps would be written once, in the reusable lock-refresh workflow and the `check` task, and cost a CI run and a commit in each consumer on each template update.
  - Lock-refresh runs mise in safe mode and mints its write token only for the push, so newly delivered template config never runs next to a write token (HLD, Key Design Decisions, "Lock files are committed, and refreshed on update PRs"). A compile step runs APM on that config, so it must keep the same separation.
  - The blend's override switches don't carry over: compile folds packaged instructions into the block as they are. A repo would override a shared rule by prose outside the markers; whether the compilation `exclude` setting could drop one shared instruction per repo wasn't read (Gaps and routes).
  - This base depends on a question the search left unsettled: whether a `.apm/instructions/` folder in this repo's package reaches consumers' `apm_modules/` at all. Compile reads dependency instructions from there (`src/apm_cli/primitives/discovery.py:283-374` at 787a97c), and package-type detection wasn't read (Gaps and routes). Holding the tenet should wait on reading it. One way round it is verified: listing each shared rule as a single-file dependency, which APM materializes itself with a `.apm/instructions/` layout (`src/apm_cli/deps/virtual_file.py:42-73` at 787a97c; see APM install below). Whether compile then folds those in wasn't read.
  - ai-rulez and rulesync also write `AGENTS.md`, but own it whole by default.

## Candidates and matrix

Ranked shortlist. The order is the skill's: hard criteria met natively, then preferences. Updates arriving through the stack's own path (Renovate PRs) is read as a requirement of the need (common use 2), so a candidate whose updates come another way has that gap whatever its H2.

1. **A copier-rendered, template-owned rule file** (native: copier and Claude Code's `.claude/rules/`). It meets all four hard criteria natively and fits the stack exactly.
   - [agent-harness](https://github.com/Marius-Juston/agent-harness) is a working precedent of the same shape: a template-owned file that a project-owned `CLAUDE.md` imports, with `CLAUDE.md` in `_skip_if_exists`.
   - *What would change its rank:* other agents becoming a hard requirement, since `.claude/rules/` is Claude Code's alone; or many per-rule overrides per repo, which copier questions handle poorly.
2. **APM install to `.claude/rules/`** (APM, in the stack). Meets H1, H2 and H4 natively. H3 is extensible, medium: its rules land beside the template's manifest, so a step on each consumer's update branch must commit the deployed rules, and a committed link must reach them. Installed by the SessionStart hook alone, they would miss sessions that run no hooks.
   - It would need no custom piece in the template repos.
   - Per-repo override is additive, small, untested: one committed link per rule under `.claude/rules/`, each dropped by a templated copier `_exclude` entry. An override switched on in an existing consumer leaves a link a person must delete, and every new shared rule file needs a template link edit (Gaps and routes).
   - It is the strongest alternative, but not close: it puts an install-and-commit step in every consumer, and a new repo needs an onboarding step to have rules before its first template update (Verdict).
   - *What would change its rank:* AD-372 accepting a per-consumer install-and-commit step and the link route's override costs; or the harness running repo hooks in every session type, which would let installed rules stay uncommitted.
3. **[rulesync](https://github.com/dyoshikawa/rulesync).** Meets H1, H2 and H3 natively.
   - Verified in source: H3 (shared rules to `.claude/rules/`).
   - H4 is extensible, small: a local rule replaces a shared one by name, and one setting (`preserveUnmanagedRuleContent`) keeps hand-written text outside its markers in root files, which it otherwise owns whole.
   - Docs only, read in full: H2 (sources pinned to a commit SHA).
   - Gap: updates through the stack's path (medium).
   - Preferences against it: a second package manager, on Node. Its APM mode reads `apm.yml` but writes nothing for Claude Code.
   - *What would change its rank:* reading (b) of overrides, or P1 made hard.
4. **[ai-rulez](https://github.com/Goldziher/ai-rulez).** Meets H1, H2 (pins and a lock with a digest) and H3 natively, verified in source. H4 is extensible, medium: it owns `AGENTS.md` and `CLAUDE.md` whole, and keeping a hand-written `CLAUDE.md` needs a setting (docs only).
   - Gap: updates through the stack's path (medium).
   - Native `AGENTS.md` output for other agents. [xberg-io/agent-conventions](https://github.com/xberg-io/agent-conventions) uses it for this need across 18 repos.
   - Preferences against it: a second package manager. By default it writes a SessionStart hook that runs an unpinned `npx ai-rulez@latest` in remote sessions.
   - *What would change its rank:* reading (b) of overrides, or P1 made hard.
5. **[AgentsMesh](https://github.com/sampleXbro/agentsmesh).** Meets H1, H2 and H3 natively, verified in source: remote extends are pinned by tag or ref and recorded in a lock, and outputs are committed, with shared rules in `.claude/rules/`. H4 is extensible, small: it owns `CLAUDE.md` whole, so a repo keeps its root text in `.agentsmesh/_root.md`. A tool that edits `CLAUDE.md` in place, as LID's `/update-lid` does, has its edits overwritten.
   - Gap: updates through the stack's path (medium).
   - *What would change its rank:* as rulesync.
6. **[harnesspm](https://github.com/tenphi/harnesspm).** A verified near-fit: H1, H2 and H4 native. H3 is extensible, medium, at a place in its code, by putting the full rule text into the committed block, which it now keeps to pointer lines. Its per-rule exclude, replace and patch give deterministic overrides.
   - Preferences against it: npm in a Python stack; about a month old.
   - *What would change its rank:* upstream taking the full-text option.
7. **APM compile with a managed section in `AGENTS.md`** ([APM](https://github.com/microsoft/apm), in the stack). A verified near-fit that meets only H1 natively, and the base if tenet 9 is held for all agents.
   - Each of H2, H3 and H4 needs a small addition; together they are medium.
   - Its compile and check steps would be written once, in the reusable lock-refresh workflow, and cost a CI run and a commit per consumer on each template update.
   - APM's Claude target changed incompatibly in 0.38.0.
   - *What would change its rank:* AD-372 holding tenet 9 for all agents.
8. **[canons](https://github.com/canons-dev/canons).** It writes a managed `AGENTS.md` block, a `CLAUDE.md` holding `@AGENTS.md`, and rule links, all committed.
   - It delivers its own fixed baseline, not a team's guidance.
   - Files change only when someone runs `canons update` (H2 partial).
   - It was created 2026-11-16.
9. **Claude Code SessionStart hook context** (native). Injection is reliable where the hook runs, and the stack already ships such a hook. But a repo's hooks don't run in a project's cloud threads or in multi-repository cloud sessions (H3 unsupported there, by the harness's design), and their context doesn't reach subagents. Excluded; it remains a building block for reminders.
10. **LID's `/update-lid` directive block** (native in this repo). Its short always-loaded core points at an on-demand skill, the shape to borrow. But each repo's copy is refreshed only when a person runs the command (H2 unsupported, by design). Excluded.

| Candidate | Class | License (file at commit) | Reason |
|---|---|---|---|
| [copier](https://github.com/copier-org/copier) (template-owned rule file) | adopt (as the blend's delivery part) | MIT (`LICENSE`, canonical text exact) | Already the stack's baseline channel; committed, separate file; Renovate copier PRs |
| [APM](https://github.com/microsoft/apm) | adopt (already adopted; the blend's source part) | Apache-2.0 (`LICENSE` at 787a97c, canonical text exact) | Versions the skills package that carries the guidance text |
| [ai-rulez](https://github.com/Goldziher/ai-rulez) | borrow ideas | MIT (`LICENSE` at 9249257; canonical text, title line missing) | A finalist. H4 is extensible, medium, and its updates arrive outside the stack's path (medium); a second package manager. Borrow its `local-override` by rule name and its lock with a digest |
| [rulesync](https://github.com/dyoshikawa/rulesync) | borrow ideas | MIT (`LICENSE` at 18f4e5b) | A finalist: meets H1-H3 natively (H2 from its docs); H4 extensible, small (one setting). A second package manager with no Renovate support. Borrow its marker mode for hand-written text |
| APM compile, managed section (part of [APM](https://github.com/microsoft/apm)) | build on, only if tenet 9 is held for all agents (see Gap comparison) | Apache-2.0 (`LICENSE` at 787a97c) | Verified near-fit; medium additions in every consumer; the managed-section setting is ignored under `--root` (verified in source) |
| APM install to `.claude/rules/` (part of [APM](https://github.com/microsoft/apm)) | reject (see Gap comparison) | Apache-2.0 (`LICENSE` at 787a97c) | A finalist. H3 is extensible, medium: rules land beside the manifest in `.config/<template>/`, so a step on each consumer's update branch must commit them and a committed link must reach them. Installed by the hook alone, they miss sessions that run no hooks. Per-repo override is small through per-rule links dropped by copier `_exclude` (untested), with a hand deletion when an override is switched on in an existing consumer. The strongest alternative, not close (Verdict) |
| [canons](https://github.com/canons-dev/canons) | borrow ideas | Apache-2.0 (`LICENSE` at b842571, appendix omitted) | Ships its own baseline; manual refresh; refuses major upgrades without a flag (borrow) |
| Claude Code SessionStart hook (native) | borrow ideas | proprietary harness | No hooks in project cloud threads or multi-repo sessions |
| LID `/update-lid` block ([lid](https://github.com/jszmajda/lid)) | borrow ideas | MIT (`LICENSE`, canonical text exact) | Short core pointing to a skill; manual, person-run refresh |
| [agent-harness](https://github.com/Marius-Juston/agent-harness) | borrow ideas | MIT (`LICENSE` at ed743cb) | The copier-plus-import shape in use; a personal template, not a tool to adopt |
| [harnesspm](https://github.com/tenphi/harnesspm) | borrow ideas | MIT (`LICENSE` at 8b6c88e) | A verified near-fit and finalist (Gap comparison). H3 needs a medium change to its code, so that the committed block carries the full text instead of pointer lines. Borrow its per-rule exclude, replace and patch layers |
| [Superpowers](https://github.com/obra/superpowers) | borrow ideas | MIT (`LICENSE` at 22f0b46) | SessionStart hook injects its core skill (verified in source, `hooks/session-start`); a user-scope plugin, absent in cloud |
| [conventions](https://github.com/guhilling/conventions) | build on (provisional near-fit, not read) | Apache-2.0 (`LICENSE` at 1d69fbb) | Fails H3: cloud sessions don't install a repo's plugins, and its hook can't reach sessions where hooks don't run; addition size unknown. Its class has a verified member (harnesspm), so it wasn't read. Borrow its hook that prints rules under the 10,000-character cap, the test enforcing the cap, and its Renovate regex pin |
| [agents-md-sync](https://github.com/trick77/agents-md-sync) | reject | MIT (`LICENSE` at 91c5ac6) | Owns `AGENTS.md` whole; no `CLAUDE.md`; a second tool for what copier does |
| [aicers/agent-instructions](https://github.com/aicers/agent-instructions) | borrow ideas | none (no license file at cb9f89a) | Marked `shared:<block>` regions, a pin file per consumer, one PR per release, drift check |
| [nooblearn2code conventions](https://gitlab.com/nooblearn2code/shared-libraries/conventions) | borrow ideas | none (no license file at 4582a94) | CI writes a marked block into every repo's `AGENTS.md` through merge requests; repo rule wins |
| [Ruler](https://github.com/intellectronica/ruler) | reject | MIT (`LICENSE` at cb99402) | H2 unsupported, verified in source: rules come only from the local `.ruler/` or a per-machine folder. A remote source with a lock would be a large addition across its config, discovery and apply code |
| [grimoire](https://github.com/grimoire-rs/grimoire) | reject | Apache-2.0 (`LICENSE` at ffb0d47) | OCI-registry package manager; vendored rules reverted on sync; a third package manager |
| [agenteq](https://github.com/sunchayn/agenteq) | reject | MIT (`LICENSE` at b99f2a0) | H3 unsupported, verified in source: it gitignores `CLAUDE.md` on every sync, by design. H4 is native |
| [@ryusenkei/conventions](https://github.com/ryusenkei-inc/toolkit/tree/main/packages/conventions) | build on (provisional near-fit, not read) | MIT (toolkit `LICENSE` at 7db7f54) | An org's npm package that each repo's `CLAUDE.md` imports from `node_modules`; fails H3 until an install runs; addition size unknown. Its class has a verified member (harnesspm), so it wasn't read |
| [AgentsMesh](https://github.com/sampleXbro/agentsmesh) | borrow ideas | MIT (`LICENSE` at a79e3c0) | A finalist (Gap comparison). Meets H1-H3 natively, verified in source: remote extends are pinned by tag or ref and recorded in a lock, outputs are committed, and a local rule replaces a shared one with the same name. H4 is extensible, small: it owns `CLAUDE.md` whole |
| [Block ai-rules](https://github.com/block/ai-rules) | reject | Apache-2.0 (`LICENSE` at b2c1cd1) | H2 unsupported, verified in source: no option, include or fetch takes rules from another repository. Another tool copying pinned files into `ai-rules/` would own the pin, which makes it a blend part, not an addition. Also deletes a hand-written `CLAUDE.md` or `AGENTS.md` on `generate` (H4). No release since 2026-05-11 |
| [vibe-rules](https://github.com/FutureExcited/vibe-rules) | reject | MIT (`LICENSE` at 814f2ba) | Installs rules from npm dependencies; inactive since 2025-08-21 (maintenance) |
| [agent-shared](https://github.com/cardene777/agent-shared) | reject | MIT (`LICENSE` at cbd3a06) | Deploys one source folder into each agent's files, installed from a pinned git commit; created 2026-11-23, one person, one star (maturity) |
| [AGENTS.lock](https://github.com/luml-ai/AGENTS.lock) | reject | MIT (`LICENSE` at f1af97a) | A lockfile-driven package manager for skills, agents and instructions: a second package manager doing APM's job, with no Renovate support found |
| [AI Dev Governance](https://github.com/cms-pm/ai-dev-governance) | borrow ideas | MIT (`LICENSE` at 7f747d7) | A rulebook pinned as a git submodule, a bootstrap block in `AGENTS.md`, and a local overlay; whether cloud sessions initialize submodules is unverified (H3) |
| [Blackout Secure Managed File Sync](https://github.com/blackoutsecure/bos-managed-file-sync-action) | borrow ideas | Apache-2.0 (`LICENSE` at 369264e) | A GitHub Action that rewrites only a marked block in files a repo owns, pinned by action ref that Renovate bumps; custom content needs a fork or an org config (H2 partial) |
| [xberg-io/agent-conventions](https://github.com/xberg-io/agent-conventions) | borrow ideas | MIT (`LICENSE` at a9640cd) | Not a tool: an organization's conventions published as ai-rulez modules to 18 repos with `local-override`; evidence for ai-rulez in use |
| [Repo Workflow](https://github.com/avalla/repo-workflow) | borrow ideas | MIT (`LICENSE`, canonical text apart from the copyright line) | One routing block in `AGENTS.md`, three-way-merge updates; installed from a source checkout (H2 partial) |
| [rulebook](https://github.com/hivellm/rulebook) | borrow ideas | Apache-2.0 (`LICENSE` at 443d6e9) | `AGENTS.override.md` imported after the generated file, a stated home for repo overrides |
| [Spec Kit](https://github.com/github/spec-kit), [OpenSpec](https://github.com/Fission-AI/OpenSpec), [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | borrow ideas | MIT; MIT; MIT plus a trademark notice | Spec Kit keeps a `SPECKIT START/END` block; OpenSpec dropped its managed block for skills; BMAD edits a marked block only after approval |

[The skill-package-managers note](2027-01-01-skill-package-managers.md) (2027-01-01) compares tools that install whole skills with their rules and hooks. For that need it replaces what this note says of dotagents, rulesync and AgentsMesh.

Other software seen and recorded: [Sentry dotagents](https://github.com/getsentry/dotagents), [apply-agent-rules](https://github.com/leek/apply-agent-rules), [rulelayers](https://github.com/DanielFerrariR/rulelayers), [Lisa](https://github.com/CodySwannGT/lisa), [ccc](https://github.com/Jerome1337/ccc), [AVM managed files](https://github.com/Azure/azure-verified-modules-managed-files), [AI Rules Sync](https://github.com/lbb00/ai-rules-sync), [Agentic OS](https://github.com/KbWen/agentic-os), [agent-guidelines](https://github.com/vladleesi/agent-guidelines), [tardigrade-ci](https://github.com/plus3it/tardigrade-ci), [Rness](https://github.com/rness-dev/rness), [AI Resource Manager](https://github.com/colchuck-ai/ai-resource-manager) (GPL-3.0), and MCP servers that serve rules on demand ([agent-rules-mcp](https://github.com/4regab/agent-rules-mcp), [mcp-policy-server](https://github.com/rcrsr/mcp-policy-server)). Each is either a generator for one repo with no versioned cross-repo source, a whole-file sync, on-demand only, or user-scope only; none is better on the hard criteria than those above.

Hosted features don't reach Claude Code sessions (H3 unsupported, docs only):
- GitHub Copilot's organization instructions apply on github.com only.
- Cursor Team Rules and Windsurf's system rules apply to their own products.

For reference, Codex reads `AGENTS.md` and documents no include, and Gemini CLI's `GEMINI.md` supports `@` imports.

Candidates that fail H1, so can only supply ideas:
- [dev-agents-sync](https://www.npmjs.com/package/@dalzoubi/dev-agents-sync): UNLICENSED.
- grekt (no link found): BUSL-1.1 per its npm metadata, which is source-available.
- [Claude-team-rules](https://github.com/JonHahn5/Claude-team-rules): no license file.
- agmd and ai-workflow-submodule (no link found for either): no license file.

Claude Code also has organization-wide managed `CLAUDE.md` (docs only). It misses H2's versioned, per-repo path: an administrator places it per machine, or through server-managed settings, which in the cloud reach only the organization's members' sessions and not Claude Tag sessions. The settings-tiers decision covers managed settings, not managed `CLAUDE.md`.

### Matrix

Support values for the serious candidates. Citations: Claude Code docs are `code.claude.com/docs/en/<page>.md`, read 2026-12-06 at Claude Code 2.1.337; APM is at v0.35.1 (787a97c) unless marked.

| Candidate | H1 | H2 | H3 | H4 | P1 | P2 | P3 |
|---|---|---|---|---|---|---|---|
| copier-rendered rule file | native (copier MIT) | native: template tags, `.copier-answers.yml`, Renovate copier manager ([docs](https://docs.renovatebot.com/modules/manager/copier/)) | native: committed; unconditional rules load at launch, symlinks followed (memory.md 168-263); the clone carries `.claude/rules/` into cloud sessions (cloud-environments.md 293) and project cloud threads (claude-projects.md 381); re-injected after compaction (context-window.md 64, 79). In a multi-repository session it likely loads only on demand (settings.md 348; memory.md 148, 192; an inference that holds for every root-file candidate) | native: separate files, never edited by an update (copier `_skip_if_exists`, HLD); precedence undefined (memory.md 92, 284) | partial: `.claude/rules/` is Claude Code's alone | native | partial: loads whole; the template chooses its size |
| [ai-rulez](https://github.com/Goldziher/ai-rulez) | native (MIT) | native: includes pinned by ref or semver, lock with digest (`internal/includes/pin.go:119-194`, `internal/lockfile/lockfile.go:366`); its updates arrive outside the stack's path, a requirement gap recorded in Gaps and routes as for rulesync and AgentsMesh | native: committed `AGENTS.md` plus `CLAUDE.md` of `@AGENTS.md` (`internal/generator/providers/render.go:960-1015`) | extensible, medium: `local-override` by name (`internal/includes/resolver.go:317-547`), but its outputs are whole files and it refuses to overwrite a hand-written one (`internal/generator/output_safety.go:470-566`) | native | extensible, medium: Renovate regex manager on the include `ref`, plus `lock` and `generate` on the PR (docs only, `github-actions.md:149` disclaims Renovate) | partial |
| [rulesync](https://github.com/dyoshikawa/rulesync) | native (MIT) | native: sources resolved to a SHA in `rulesync.lock` (`docs/guide/declarative-sources.md:152-376`) | native: shared rules to `.claude/rules/*.md` (`src/features/rules/claudecode-rule.ts:64-140`); outputs meant to be committed (`docs/faq.md`) | extensible, small: local beats fetched by name (`src/features/rules/rules-processor.ts:1319-1405`), but a root file is owned whole by default (`src/features/rules/tool-rule.ts:238-294`); the setting `preserveUnmanagedRuleContent` keeps hand text outside markers (`src/features/rules/rule-managed-block.ts:1-176`) | native | extensible, medium: regex manager on `source@ref` | partial |
| APM compile, managed section | native (Apache-2.0) | extensible, small ×2: refresh on the update PR, staleness check; Renovate's apm manager runs only `apm install` ([docs](https://docs.renovatebot.com/modules/manager/apm/)) | extensible, small: target claude writes no `AGENTS.md` at 0.35.1 (`src/apm_cli/core/target_detection.py:264-308`); the public `--target codex` option supplies it (`src/apm_cli/commands/compile/cli.py:1175-1300`) | extensible, small: setting ignored under `--root` (`src/apm_cli/compilation/agents_compiler.py:175-257`, `src/apm_cli/commands/compile/cli.py:891`) | native | partial | partial: folds every unconditional instruction in |
| APM install to `.claude/rules/` | native | native | extensible, medium: rules land in `.config/<template>/.claude/rules/`, loaded only on demand (`src/apm_cli/integration/instruction_integrator.py:367-395`; memory.md 168-192). A committed link from `.claude/rules/` (memory.md 257-272) and a step committing the deployed rules on each update branch supply H3. Installed by the SessionStart hook alone, they would miss project threads and multi-repo sessions, which run no repo hooks | native: rule files owned by name | partial: APM emits other agents' rule dirs | native | partial |
| SessionStart hook context | n/a (harness) | extensible, small: prints a file a pinned tool installed | unsupported: a repo's hooks don't run in project cloud threads (claude-projects.md 385) or multi-repo sessions (settings.md 348); not passed to subagents (sub-agents.md 1134-1160) | partial: beside `CLAUDE.md`, no precedence (hooks.md 238-268) | unsupported | extensible, small: the stack's hook already installs skills (`.claude/hooks/session-start.sh`) | partial: 10,000-character cap per string (hooks.md 1102-1106) |
| [canons](https://github.com/canons-dev/canons) | native | partial: npm pin, but files change only on `canons update` | native: committed block, import and links | partial: refuses to overwrite hand edits to managed content | native | partial | native: short block |
| LID `/update-lid` | native (MIT) | unsupported: the refresh is an interactive agent walk a person starts, by design (`.claude/skills/update-lid/SKILL.md:26-30, 55-74`) | native once written | partial: no markers; drift offered for confirmation (`SKILL.md:32, 43-47`) | native | partial | native: small core |
| [harnesspm](https://github.com/tenphi/harnesspm) | native | native: npm package versions | extensible, medium, at a place in its code: only pointer lines are committed (`src/outputs.ts:475, 490` at 8b6c88e). An option to commit the full text attaches at `src/config.ts:12-22` and both call sites; the renderer already inlines when not compact. A hook that fetches the text instead wouldn't run in every cloud session | native: managed block; per-rule exclude, replace and patch in the project layer | partial: Claude and Codex | unsupported: npm in a non-Node stack | native |
| [Superpowers](https://github.com/obra/superpowers) | native | native: plugin version | partial: user-scope plugin; cloud sessions don't install a repo's marketplaces (docs) | native | unsupported | partial | partial |
| [conventions](https://github.com/guhilling/conventions) | native | native: tag pin in `.claude/settings.json`, Renovate regex manager | extensible, size unknown (class provisional): cloud sessions don't install the plugin, and a hook doesn't run in every cloud session (docs); not read | native: separate hook context | unsupported | partial | native: 10,000-character cap enforced by a test |
| [agenteq](https://github.com/sunchayn/agenteq) | native | partial: tag pin, moved only by `sync --update-pins` | unsupported: `sync` gitignores `CLAUDE.md` every time (`sync-guidelines-stage.ts:136-143` at b99f2a0) | native: the repo's own `.ai/GUIDELINES.md` is appended after the remote guidelines; the hand-edit guard covers only generated files | native | unsupported: no Renovate | unverified |
| [@ryusenkei/conventions](https://github.com/ryusenkei-inc/toolkit/tree/main/packages/conventions) | native | native: npm version | extensible, size unknown (class provisional): the import resolves only after an install; not read | native: repo text beside one import line | unsupported | unsupported: npm in a non-Node stack | partial |
| [Ruler](https://github.com/intellectronica/ruler) | native | unsupported: rules only from `.ruler/` or a per-machine folder (`src/core/ConfigLoader.ts:75-129`, `src/core/FileSystemUtils.ts:199-237` at cb99402); a remote source would be large | partial: outputs gitignored by default; `[gitignore] enabled = false` commits them (`src/core/apply-engine.ts:1281-1328`) | native | native | unsupported | partial |
| [AgentsMesh](https://github.com/sampleXbro/agentsmesh) | native | native: remote extends pinned by `@tag` or `#ref` and recorded in `.agentsmesh/.lock` (`src/config/remote/remote-source.ts:86-158`, `src/config/core/lock.ts:170-183` at a79e3c0); the documented `version:` field is ignored (`src/config/resolve/resolver.ts:83-87`) | native: root rule to `CLAUDE.md`, others to `.claude/rules/`, outputs committed (`src/targets/claude-code/generator.ts:31-56`, `src/cli/commands/init-apply.ts:33-40`) | extensible, small: a local rule replaces a shared one of the same name (`src/canonical/load/merge.ts:31-62`), but a hand-written `CLAUDE.md` is overwritten whole (`src/core/generate/merge-policy.ts:27-46`). A repo keeps its root text in `.agentsmesh/_root.md`, which `init` imports from an existing file (`src/cli/commands/init-apply.ts:33-40`) | native | extensible, medium: a regex manager on `extends[].source` (`src/config/core/schema.ts:32-49`), then `generate` on the update branch | partial |
| [Block ai-rules](https://github.com/block/ai-rules) | native | unsupported: no option, include or fetch takes rules from another repository (whole CLI and config reference read at b2c1cd1); another tool would own the pin | native: outputs committed by default | partial: `generate` deletes a hand-written `CLAUDE.md` or `AGENTS.md` | native | unsupported | partial |

Maintenance, maturity and runtime (P4, P5, P6), from each repo's metadata on 2026-12-06, as the run's records give them. One rule is applied evenly for P6: native for a single binary, or for Python, which the consumer stack already carries; partial for a tool that needs Node, which mise can pin but a Python consumer otherwise doesn't need.

| Candidate | P4 maintenance | P5 maturity | P6 runtime |
|---|---|---|---|
| copier | native: copier-org, pushed 2026-11-28 | native: v9.19.1, since 2011 | native: Python, in the stack |
| APM (compile and install) | native: Microsoft, active | partial: 0.x; breaking change in 0.38.0 | native: pinned in `mise.toml` |
| ai-rulez | native: 10 contributors, pushed 2026-12-05 | native: since 2025-06; 69 releases in three months | native: Go single binary (also on npm, PyPI, Homebrew) |
| rulesync | native: 94 contributors, pushed 2026-12-05 | native: since 2025-06; 93 releases in three months | native: a single binary, or Node |
| canons | unverified | partial: created 2026-11-16, no stars | partial: Node 22+ |
| harnesspm | partial: a personal repo | partial: about a month old; about 12k npm downloads a month | partial: Node |
| conventions | partial: a personal repo, one star | partial: created 2026-10-31 | native: plugin hook scripts |
| agenteq | partial: a personal repo | partial: created 2026-08-09, last push 2026-10-29, npm 1.6.5, 7 stars | partial: Node |
| @ryusenkei/conventions | partial: one company's toolkit, no stars | partial: npm 0.11.0, created 2026-10-15 | partial: Node 24+ |
| Ruler | native: active | partial: its README labels it a "Beta Research Preview", though it has about 640k npm downloads a month | partial: Node |
| AgentsMesh | native: pushed 2026-12-03 | partial: v0.44.0 | native: a standalone binary, or Node |
| Block ai-rules | partial: idle since 2026-05-11 | partial: v1.7.0 | native: Rust binary |
| SessionStart hook, `.claude/rules/` | native: Anthropic | native | native |
| LID `/update-lid` | partial: one owner | partial: created 2026-04-11 | native: skill text |
| Superpowers | native: active | native: 57 releases | native: plugin |

Blends considered:
- **copier plus APM** (chosen). The text is authored in the skills package, copier delivers it as a committed rule file, and the medium sync piece keeps the template's copy equal to the pinned package.
- **copier plus a SessionStart hook** that prints the same text. Rejected: it adds nothing where the rule file already loads, since unscoped rules are also re-injected after compaction (context-window.md 64, 79). It can't help in the sessions where a repo's hooks don't run, and its context doesn't reach subagents, which load project rules (sub-agents.md 1142).
- **ai-rulez inside the template.** The template would carry `.ai-rulez/config.toml` with an include of the skills package's rules. That trades copier's answers for per-rule `local-override`, at the cost of a second update channel and whole-file ownership of `CLAUDE.md` and `AGENTS.md`. Any of the generators could stand in the same place; if per-rule overrides become common (reading (b)), rulesync is the first to weigh: its coexistence addition is one setting (small) that keeps hand-written text, LID's block included, outside its markers, while ai-rulez and AgentsMesh own root files whole.

### Scenario walk

| Scenario | copier blend | ai-rulez | rulesync | APM compile | APM install to `.claude/rules/` |
|---|---|---|---|---|---|
| New repo, first session (local or cloud) | `copier copy` renders the rule file; committed; loads at launch | `generate` output committed; loads | committed outputs load | committed `AGENTS.md` loads through `@AGENTS.md` | a freshly rendered repo has no committed rules until its first template update runs the install-and-commit step, unless onboarding adds a hand `apm install` and commit; until then they arrive only where the hook runs |
| Guidance release reaches every repo | skills tag → Renovate apm PR in the template repo, whose sync step updates the template's source in the same PR → template tag → Renovate copier PR in each consumer, automerged when clean | its own `update@v5` action PRs beside Renovate's, or a regex manager plus a lock-and-generate step | a scheduled `install --update` job beside Renovate, or a regex manager plus an install-and-generate step | the copier PR updates the lock; a compile step in the reusable lock-refresh workflow refreshes the block | the copier PR updates the lock; a step in the reusable lock-refresh workflow installs and commits the new rules |
| Repo keeps its own rules, overrides one | own files untouched; override through a switch the template offers, otherwise a hand edit to the template-owned file that `copier update` replays | `local-override` by rule name, deterministic | local file wins by name | rules outside the markers survive (once the setting is honoured under `--root`); override by prose | own rule files untouched; override by a switch that drops that rule's committed link (`_exclude`); a replacement goes in the repo's own rule file. Switched on in an existing consumer, the old link stays until a person deletes it |
| A new shared requirement | one edit in the skills package; flows as above | edit the shared repo, tag | edit the source, tag | edit the instruction, tag | edit the instruction, tag |
| Fresh CI clone | file present | present | present | present | present, once committed |
| Reader on GitHub | the update PR's diff shows the rule change in each consumer | the PR shows regenerated files | as ai-rulez | the PR shows the recompiled block | the PR shows the committed rule change |
| LID's `/update-lid` writes its block into the instruction file | untouched: a separate file | conflicts: `generate` owns `AGENTS.md` and `CLAUDE.md` and refuses a file it didn't write | conflicts unless the marker mode is on | coexists: the block sits outside the markers, but each repo edit outside them changes the Build ID in the managed block | untouched: separate files |
| Another agent (Codex) opens the repo | gets only what the repo-owned `AGENTS.md` says | gets the shared text | gets the shared text | gets the shared text | gets nothing from the rules |

[AgentsMesh](https://github.com/sampleXbro/agentsmesh) walks as rulesync does in every row but LID's block, which it overwrites, since it owns `CLAUDE.md` whole. [harnesspm](https://github.com/tenphi/harnesspm), with its H3 change made upstream, walks as rulesync does too, with a managed block in `AGENTS.md` that keeps LID's text outside it. Without that change, a fresh clone gets pointer lines only.

The walk leaves the classifications unchanged.

## Near-fits and gaps

### Near-fit classes

The gap comparison ran, so each class was finished as step 10 requires. Its members were read in rank order until one was a verified near-fit or none remained, and each class ends below with a verified near-fit or with every member read.

APM install to `.claude/rules/` is a verified near-fit on H3 alone (Gaps and routes), in a class of its own.

[Superpowers](https://github.com/obra/superpowers), [canons](https://github.com/canons-dev/canons) and [Repo Workflow](https://github.com/avalla/repo-workflow) are not in any class. Each delivers its own fixed methodology or baseline, not a team's guidance, which is a ground that isn't a gap.

| Class (the hard criteria its members fail) | Member | Verified | After the reading |
|---|---|---|---|
| H2, H3, H4 | APM compile, managed section | yes | verified near-fit: each gap has an addition point (Gaps and routes) |
| H3 (a fresh clone lacks the guidance until something installs it) | [harnesspm](https://github.com/tenphi/harnesspm) | yes (8b6c88e) | verified near-fit. The committed `AGENTS.md` block holds only one pointer line per rule, hard-coded at `src/outputs.ts:475, 490`. A change to its code supplies H3 by putting the full text in the committed block: medium, at `src/config.ts:12-22` and both call sites, and the renderer already inlines when not compact. Its other addition, a committed SessionStart hook running `help <package>` (`src/commands.ts:1178-1215`), can't reach project cloud threads or multi-repo sessions (claude-projects.md 385; settings.md 348). H2 and H4 are native |
| H3 | [conventions](https://github.com/guhilling/conventions), [@ryusenkei/conventions](https://github.com/ryusenkei-inc/toolkit/tree/main/packages/conventions) | no (class provisional) | not read: the class has a verified near-fit, harnesspm, so step 10 reads no further members |
| H3 (moved from "H3, H4": H4 turned out native) | [agenteq](https://github.com/sunchayn/agenteq) | yes (b99f2a0) | excluded: H3 unsupported. `sync` gitignores `CLAUDE.md` every time it writes it, with no option to skip that (`sync-guidelines-stage.ts:136-143`), and committing generated files is against its design. Its one addition, a committed SessionStart hook running `sync`, can't reach sessions that run no repo hooks, and a failed clone of the remote only warns. H4 is native: the repo's own `.ai/GUIDELINES.md` is appended after the remote guidelines |
| H2, H3, H4 (partial) | Claude Code SessionStart hook | yes (docs) | excluded: H3 unsupported in the sessions where a repo's hooks don't run, which is the harness's design (claude-projects.md 385; settings.md 348); no addition point |
| H2, H4 (a person must run a refresh) | LID `/update-lid` | yes | excluded: H2 unsupported, since the refresh is an interactive agent walk with confirmations by design (`.claude/skills/update-lid/SKILL.md:26-30, 55-74`) |
| H2 (no versioned cross-repo source) | [AgentsMesh](https://github.com/sampleXbro/agentsmesh) | yes (a79e3c0) | moved to the class "H4" alone: it meets H2 and H3 natively. It is a verified near-fit there, since its H4 addition point is read (Gaps and routes), and a finalist |
| H2 | [Ruler](https://github.com/intellectronica/ruler) | yes (cb99402) | excluded: H2 unsupported. No remote source in its config or CLI, and adding one with a lock would be large, across config loading, rule discovery and the apply engine. A small outside step could copy pinned files into `.ruler/`, but the pin would then belong to that other tool |
| H2 | [Block ai-rules](https://github.com/block/ai-rules) | yes (b2c1cd1) | excluded: H2 unsupported. Its whole CLI and config reference has no option, include or fetch that takes rules from another repository; the claim that it never fetches over the network is at snippet depth. Another tool could copy pinned files into the top level of `ai-rules/`, but that tool would own the pin, which makes it a blend part, not an addition. The class ends with every member read and none verified |

### Gaps and routes

| Candidate | Gap | Class of gap | Addition point or evidence | Size | Routes open (size by each) | Recommended |
|---|---|---|---|---|---|---|
| [copier](https://github.com/copier-org/copier) | Override of one shared rule by a repo (common use 3) | additive | copier questions in `copier.yml` and Jinja conditions in the rule file: a public extension point (settings). Template change, the developer's own repo | small per rule | extend (small) | extend; change it in the template's own repo |
| [APM](https://github.com/microsoft/apm) | The sync needs the guidance file at the pinned version; whether a `.apm/instructions/` folder in this repo's package reaches consumers' `apm_modules/` | unsettled | `detect_package_type` not read (`src/apm_cli/models/validation.py:340-470`) | unknown | unknown | unknown. The custom piece doesn't depend on it, since it reads the file from the lock file's resolved commit |
| APM compile (verified near-fit) | H2: the update PR leaves the compiled block stale | additive | public CLI (`src/apm_cli/commands/compile/cli.py:1175-1300`) called by a CI step on Renovate branches, like this repo's lock-refresh workflow | small | wrap (small) | wrap |
| APM compile | H2: no staleness check | additive | the same CLI, recompiled into a scratch copy and diffed | small | wrap (small) | wrap |
| APM compile | H3: target claude writes no `AGENTS.md` at 0.35.1 | additive | the public `--target codex` option (`src/apm_cli/commands/compile/cli.py:1175-1300`); since 0.38.0 the claude target writes `AGENTS.md` itself (v0.39.4 `claude_agents_md.py`) | small | extend (small) | extend |
| APM compile | H4: managed-section setting ignored under `--root` | additive | a root `apm.yml` stub with only `compilation:` (setting; side effects unverified), or `AgentsCompiler` called from a wrapper (undocumented interface, `agents_compiler.py:111-173`), or a one-line fix passing the source root to `CompilationConfig.from_apm_yml` (`cli.py:891`; v0.39.4 already has a `project_root` parameter the command doesn't pass) | small | extend (small), wrap (small), contribute upstream (small), fork (small) | extend; receptiveness not checked |
| [ai-rulez](https://github.com/Goldziher/ai-rulez) | Updates through the stack's update path, a requirement of the need (its own `update@v5` action is a second channel whose guidance version can drift from the skills version the template pins) | additive | the include pin is plain TOML in `.ai-rulez/config.toml` (`internal/includes/pin.go:121-143, 421-436` at 9249257), which a Renovate regex manager in the shared preset bumps; then `ai-rulez lock` and `generate` run on the update branch in the reusable lock-refresh workflow (public CLI) | medium | wrap (medium) | wrap |
| [ai-rulez](https://github.com/Goldziher/ai-rulez) | H4: a hand-written `CLAUDE.md` beside its output | additive | the setting `skip_outputs = ["claude_md"]` (`internal/config/skip_outputs.go:55-68` at 9249257), with shared always-on rules routed to `.claude/rules/` through `targets` (docs only: `website/src/content/docs/agents-md.md:205-216`) | medium | extend (medium) | extend |
| [rulesync](https://github.com/dyoshikawa/rulesync) | Updates through the stack's update path (no Renovate support) | additive | the pin `"source": "owner/repo@vX.Y.Z"` in `rulesync.jsonc` (docs only, read in full: `docs/guide/declarative-sources.md:59, 95-101, 360` at 18f4e5b), bumped by a Renovate regex manager; then `install` and `generate` run on the update branch | medium | wrap (medium) | wrap |
| [rulesync](https://github.com/dyoshikawa/rulesync) | Coexistence with a hand-written root file | additive | the setting `preserveUnmanagedRuleContent: true` (`src/features/rules/tool-rule.ts:238-294` at 18f4e5b); the first run after turning it on replaces a root file that has no markers yet | small | extend (small) | extend |
| [AgentsMesh](https://github.com/sampleXbro/agentsmesh) | Updates through the stack's update path (no Renovate support found) | additive | the pin `extends[].source` in `agentsmesh.yaml` (`src/config/core/schema.ts:32-49` at a79e3c0), bumped by a Renovate regex manager; then `generate` runs on the update branch and commits the outputs and `.agentsmesh/.lock`, or `check` fails (`src/core/check/lock-sync.ts:61-93`) | medium | wrap (medium) | wrap |
| [ai-rulez](https://github.com/Goldziher/ai-rulez) | Coexistence with a repo-owned `AGENTS.md` (and LID's block in it) | additive | even with `skip_outputs = ["claude_md"]` it writes `AGENTS.md` whole (`internal/generator/providers/render.go:960-1015` at 9249257); adding `agents_md` to `skip_outputs` (`internal/config/skip_outputs.go:55-68`) keeps the repo's file but drops the shared text other agents would read | small | extend (small) | extend, at the cost of P1 |
| [AgentsMesh](https://github.com/sampleXbro/agentsmesh) | H4: coexistence with a hand-written `CLAUDE.md`, and with LID's block | additive | the repo's root text lives in `.agentsmesh/_root.md`, which `init` imports from an existing `CLAUDE.md` (`src/cli/commands/init-apply.ts:33-40` at a79e3c0); generate then overwrites `CLAUDE.md` whole (`src/core/generate/merge-policy.ts:27-46`; the Claude Code target sets no merger for it, `src/targets/claude-code/index.ts:143`), so a tool that edits `CLAUDE.md` in place, as `/update-lid` does, loses its edits at the next generate | small | extend (small) | extend; LID's block must then be kept in `_root.md` by hand after each `/update-lid` run |
| [harnesspm](https://github.com/tenphi/harnesspm) | H3: only pointer lines are committed | additive | a place in its code: an option for the full text in the committed block, at `src/config.ts:12-22` and the call sites at `src/outputs.ts:475, 490` (8b6c88e); the renderer already inlines when not compact | medium | contribute upstream (medium), fork (medium) | contribute upstream as a pull request, with a fork until it is merged; no conditions stated (Upstream receptiveness) |
| [harnesspm](https://github.com/tenphi/harnesspm) | Updates through the stack's update path | not classified: the reason against it is already given by its H3 gap and preferences (Gap comparison) | not read | — | — | — |
| APM install to `.claude/rules/` (verified near-fit) | H3: rules land beside a nested manifest, uncommitted | additive | a template-owned committed link `.claude/rules/<template>` → `.config/<template>/.claude/rules` (memory.md 257-272), and a step on each consumer's update branch that runs `apm install --frozen` and commits the deployed rules (public CLI; `src/apm_cli/integration/instruction_integrator.py:335-517` at 787a97c), in the reusable lock-refresh workflow. Without the commit, rules installed by the SessionStart hook miss sessions that run no repo hooks | medium | wrap (medium) | wrap |
| APM install to `.claude/rules/` | Override of one shared rule by a repo (common use 3) | additive | a dependency can be one instruction file pinned to a ref (`src/apm_cli/models/dependency/reference.py:1203-1323` at 787a97c), materialized with a `.apm/instructions/` layout (`src/apm_cli/deps/virtual_file.py:42-73`) and deployed to `.claude/rules/` like a full package's (`instruction_integrator.py:98-110, 335-517`), a public extension point. The template renders one per-file entry per shared rule, each behind a copier switch. `apm install --frozen` ignores lock entries missing from the manifest, so a template-owned lock listing every rule passes when a switch drops one (`install/plan.py:500-559`). With switches the template's manifest becomes `apm.yml.jinja` (copier renders only `.jinja` files by default). Renovate refreshes the lock by running `apm install` beside the manifest, which needs a rendered `apm.yml` the template repo lacks, so this route needs a template-repo step to keep the pins and lock (medium). Renovate's file pattern `apm\.ya?ml` is only a default that `managerFilePatterns` can extend; docs only. Two more of its costs: each new shared rule file needs a template edit, and whether `apm audit`'s orphan check flags the dropped entries wasn't read. **A second route, links, needs no such step:**<br>• A plain `apm.yml` installs every rule, and the template ships one committed link per rule under `.claude/rules/`, each dropped by a switch through a templated `_exclude` entry or conditional name (copier `configuring.md:584-640, 1116-1137`; copier-python already sets `_preserve_symlinks` and uses conditional names, `copier.yml:5-9`). These per-rule links replace the H3 row's single directory link, which would still load every rule.<br>• Its costs: a template link edit per new or renamed rule; an override switched on in an existing consumer leaves the old link, since copier's update never deletes a symlink (HLD), so a person deletes it or both rules load; and the unlinked copy under `.config/<template>/` can load on demand there.<br>• Untested: that `_exclude` drops a preserved symlink. A per-file link in `.claude/rules/` loads (docs only: memory.md 265-270). Like the H3 step, this route rests on the unread package-type question.<br><br>Either route: a replacement must drop the shared rule, or both load | small (links) or medium (per-file entries) | extend: links (small), or per-file entries plus a template-repo step (medium) | extend, by links |
| APM compile | Override of one shared rule by a repo (common use 3) | not classified: the reasons against it are already given (Gap comparison) | the block holds packaged instructions as they are; a repo's prose sits outside the markers. Whether the compilation `exclude` setting could drop one shared instruction per repo wasn't read | — | — | — |

### Upstream receptiveness

One record, for [harnesspm](https://github.com/tenphi/harnesspm). It is the one finalist with a gap that opens neither wrap nor extend: H3, at a place in its code. Its update-path gap is unclassified, but a record is made anyway, since that gap can't change how its H3 change would be proposed. No route recommended for the verdict's bases changes a candidate's code. The other finalists' gaps each open wrap or extend: APM compile's `--root` gap also opens contribute upstream, but extend is open.

| Field | Value | Read on |
|---|---|---|
| Outside merges | Of 83 closed pull requests: 82 merged; 0 of the merged from outside, so no median ("n/a"); 0 from outside closed unmerged | 2026-12-06 |
| Outside requests | Of 27 closed issues: 0 from outside; 0 of those closed as completed | 2026-12-06 |
| Open backlog | 0 open pull requests; median age of those from outside "n/a" | 2026-12-06 |
| The gap's issue | None found asking for the full text in the committed block. Queries: "compact agents block full text", "inline rules AGENTS.md", "compact", open and closed. The owner's own [#45](https://github.com/tenphi/harnesspm/issues/45) (closed as completed by the owner) and its pull request [#47](https://github.com/tenphi/harnesspm/pull/47) made the block compact by design; no maintainer reply on a request to undo it, since none was found | 2026-12-06 |
| Contribution policy | Archived: no. Pull requests: accepted (`has_pull_requests` true, creation policy "all"). Issues: accepted. No contribution guide, issue or pull-request template in the repo, and no owner `.github` repository (404). The README says nothing on outside or AI-assisted contributions; its one line on improving rules is about agents editing a package's rules by pull request (`README.md:16` at 8b6c88e). None stated | 2026-12-06 |

Answers:
1. Archived: no.
2. Pull requests accepted: yes.
3. Issues accepted: yes.
4. Pull requests turned outside work away: no (none from outside).
5. Pull requests going unmerged: no.
6. Issues turned outside work away: no (none from outside).
7. Maintainers refused this gap: no. No request for it was found, though the compact block is the owner's deliberate design (#45).

Upstream is not unreceptive. The recommendation is to contribute upstream with a fork carrying the change until it is merged, proposed as a pull request (2 is yes, 5 is no), with no conditions stated. Since the owner chose the compact block, an issue that first asks whether a full-text option is welcome may be the better opening; that is the developer's call.

### Gap comparison

Run because the blend's custom piece is medium. The finalists are the verified candidates no hard criterion excludes:
- the copier-rendered rule file, the blend's own delivery part;
- ai-rulez and rulesync;
- AgentsMesh, a verified near-fit on H4;
- harnesspm, a verified near-fit on H3;
- APM compile, a verified near-fit on H2, H3 and H4;
- APM install to `.claude/rules/`, a verified near-fit on H3.

The gaps compared are hard criteria and requirements from the need, including updates arriving through the stack's own path (common use 2). Unmet preferences are not gaps, and where a reason below weighs one, it is named as a preference. Each finalist's gaps are rows in Gaps and routes; the sizes here come from those rows.

- **copier rule file.** One gap: a per-repo override, small for each rule. Its delivery has no gap; the custom piece (medium) keeps its source equal to the skills package.
- **ai-rulez.** Updates (medium, wrap); a hand-written `CLAUDE.md` (medium, extend); a repo-owned `AGENTS.md` (small, extend, at the cost of P1). Together: medium. Its default SessionStart hook, which runs an unpinned `npx ai-rulez@latest` in remote sessions, needs a setting to pin or turn it off.
- **rulesync.** Updates (medium, wrap); a hand-written root file (small, extend). Together: medium.
- **AgentsMesh.** Updates (medium, wrap); a hand-written `CLAUDE.md` (small, extend, with LID's block kept in `_root.md` by hand). Together: medium.
- **harnesspm.** H3 (medium, at a place in its code: contribute upstream or fork). Updates not classified.
- **APM compile.** H2's refresh and staleness check (small each, wrap), H3's target (small, extend) and H4's setting under `--root` (small, extend or contribute upstream). The override of one shared rule is not classified. Together: medium.
  - The H2 steps would be written once, in the reusable lock-refresh workflow and the `check` task, and run in each consumer on each template update.
  - They need lock-refresh's separation of new config from the write token.
- **APM install to `.claude/rules/`.** H3 (medium, wrap): a committed link, plus a step committing the deployed rules on each update branch. Override of one shared rule (small, by links): per-rule links dropped by copier `_exclude`, untested. Together: medium, with the work in every consumer.

Every finalist's additions together are medium, the same size as the blend's custom piece. So no size settles the choice, and the reasons below are judgments between equal sizes, which step 10 allows. They weigh three things:
- where the work runs: once per template repo, or in every consumer on every update;
- whether a new tool joins the stack, which is a preference;
- whether LID's `/update-lid` block, an existing tool that edits instruction files in place, keeps working.

| Finalist | What the custom piece would duplicate of it | Why it isn't the better base |
|---|---|---|
| copier rule file | Nothing: the custom piece supplies its source, and copier renders and updates it | The verdict builds on it. The custom piece is built apart from copier because templates are declarative: no copier tasks, migrations or Jinja extensions, so the hosted Renovate app can update unattended |
| [ai-rulez](https://github.com/Goldziher/ai-rulez) | Fetching the shared text at a pinned version and writing it into each repo | **After its additions (medium together):**<br>• Its update step (the updates row) runs in every consumer on every update; the custom piece runs once per template repo.<br>• Keeping a repo-owned `AGENTS.md`, and LID's block in it, means skipping its `AGENTS.md` output (the `AGENTS.md` row), which drops the P1 benefit it has over the blend.<br>• A second package manager joins the stack (preference).<br><br>Under reading (b) of common use 3 it competes with rulesync, AgentsMesh and harnesspm, which also override by name |
| [rulesync](https://github.com/dyoshikawa/rulesync) | The same | **After its additions (medium together):**<br>• Its update step runs in every consumer on every update (the updates row).<br>• Its root-file marker mode (small) keeps LID's block, so on coexistence it matches the blend.<br>• A second package manager, on Node, joins the stack (preference). Its APM mode can't stand in for the custom piece, since it writes nothing for Claude Code (`src/lib/apm/apm-install.ts:38-56`).<br><br>Its difference from the blend is where the work runs and the new tool. Under reading (b) it is the strongest generator, since its coexistence addition is the smallest and keeps LID's block |
| [AgentsMesh](https://github.com/sampleXbro/agentsmesh) | The same | **After its additions (medium together):**<br>• Its update step runs in every consumer on every update (the updates row).<br>• It overwrites `CLAUDE.md` on each generate, so LID's block needs moving into `_root.md` by hand after each `/update-lid` run (the H4 row): a recurring hand step.<br>• A second package manager joins the stack (preference) |
| [harnesspm](https://github.com/tenphi/harnesspm) | Fetching the shared text at a pinned version and writing it into each repo | **Its H3 gap needs a change to its code (medium; the H3 row).** Its owner made the compact block by design (#45), so the change may not be taken, and a fork would carry it meanwhile. The blend's custom piece needs no one else's change.<br>• npm in a Python stack, about a month old (preferences).<br><br>Its per-rule exclude, replace and patch would suit reading (b) |
| APM compile, managed section | Copying packaged instruction text into a committed file | Its additions together are medium.<br>• Its H4 addition rests on a manifest stub with unverified side effects, or on an upstream change.<br>• Its Build ID, a hash over the whole file, changes the managed block whenever a repo edits its own text outside the markers. Each such edit then needs a recompile before the staleness check passes (`build_id.py:26-41` at 787a97c).<br><br>It is the base within the stack if tenet 9 is held for all agents (Verdict) |
| APM install to `.claude/rules/` | The whole sync | **The strongest alternative. After its additions (medium together):**<br>• Its H3 step (the H3 row) installs APM, runs it on newly delivered template config and commits rules in every consumer on every update. That is new to lock-refresh, which installs no tools and runs only `mise lock`, needs the same separation from the write token as compile's step, and is an exception to the HLD's "installed, not committed". The blend's custom piece runs once per template repo.<br>• Its overrides by links (the override row) are small but untested. They cost a template link edit per new or renamed rule, and a hand deletion when an override is switched on in an existing consumer. A rule left out of the template's links is silently not loaded at launch.<br>• Its rules arrive as one file per rule, not one composed file.<br><br>It needs no custom piece, but a new repo has no committed rules until its first template update (the step runs only on Renovate PRs) unless onboarding adds a hand install and commit. Its delivery also rests on the unread package-type question, whose verified fallback is per-file entries. The judgment is not close. It turns on the per-consumer step, with its exception to "installed, not committed" and its write-token separation, and on these override costs, against the blend's once-per-template-repo piece and its switch-rename coupling. Left uncommitted and installed by the hook, it would miss sessions that run no repo hooks |

Every finalist has at least one additive gap. The custom piece is built apart from APM, rather than as additions to APM install, because those additions put an install-and-commit step in every consumer (the APM install row above).

## Limitations checked in source

Verified:
- **APM 0.35.1 managed-section mode and `--root`.** Text outside `<!-- apm:start -->`/`<!-- apm:end -->` is kept byte for byte, and a missing or duplicated marker is an error. Under `--root`, the `compilation:` block is read from the deploy root, so a template-owned manifest in `.config/<template>/` can't turn the mode on. *Verified in source* (`src/apm_cli/compilation/managed_section.py:26-96`, `agents_compiler.py:175-257`, `cli.py:891-903` at 787a97c; unchanged in substance at v0.39.4 b6aa9f3).
- **APM compile and the target.** It has no check or diff mode, *verified in source* (whole option list, `cli.py:1175-1300`). Target claude at 0.35.1 writes no `AGENTS.md` (`target_detection.py:264-308`). 0.38.0 moved always-on Claude instructions into `AGENTS.md` imported by `CLAUDE.md` (v0.39.4 `src/apm_cli/compilation/claude_agents_md.py`; `CHANGELOG.md:122, 263-270`).
- **APM install's deploy location.** `apm install` writes unconditional instructions to `<deploy root>/.claude/rules/<name>.md`, beside the manifest, *verified in source* (`src/apm_cli/integration/instruction_integrator.py:335-517, 783-806`).
- **Renovate's apm manager** updates pins and runs `apm install` (or `apm install --update`) only. *Docs only* ([manager page](https://docs.renovatebot.com/modules/manager/apm/)).
- **ai-rulez** (at 9249257):
  - pins, lock and digest check: `internal/includes/pin.go:119-194`, `internal/lockfile/lockfile.go:366`;
  - `local-override` by default: `internal/includes/resolver.go:317-547`;
  - refuses to overwrite a hand-written root file: `internal/generator/output_safety.go:470-566`;
  - default SessionStart hook in remote sessions falls back to unpinned `npx`/`uvx`: `internal/config/session_start.go:94, 140-196`.

  All *verified in source*. No Renovate support is *docs only* (`website/src/content/docs/github-actions.md:149`).
- **rulesync** (at 18f4e5b):
  - local beats fetched by name: `src/features/rules/rules-processor.ts:1319-1405`;
  - `CLAUDE.md` owned whole unless `preserveUnmanagedRuleContent` is set: `src/features/rules/tool-rule.ts:238-294`;
  - APM mode deploys to `.github/` only: `src/lib/apm/apm-install.ts:38-56`;
  - no Renovate or Dependabot support: whole-clone grep.

  All *verified in source*.
- **The near-fit readings** (step 10's finished classes), all *verified in source*:
  - harnesspm commits only pointer lines (`src/outputs.ts:475, 490` at 8b6c88e), and `help` fetches packages with nothing installed (`src/commands.ts:1178-1215`);
  - agenteq gitignores `CLAUDE.md` on every sync (`sync-guidelines-stage.ts:136-143` at b99f2a0);
  - AgentsMesh pins extends by tag or ref and locks them (`src/config/remote/remote-source.ts:86-158`, `src/config/core/lock.ts:170-183` at a79e3c0) but ignores the documented `version:` field (`src/config/resolve/resolver.ts:83-87`), and overwrites a hand-written `CLAUDE.md` whole (`src/core/generate/merge-policy.ts:27-46`, with no merger set for it at `src/targets/claude-code/index.ts:143`);
  - harnesspm's full-text option would attach at `src/config.ts:12-22` and the call sites at `src/outputs.ts:475, 490` (8b6c88e), a medium change to its code;
  - Ruler takes rules only from local folders (`src/core/ConfigLoader.ts:75-129`, `src/core/FileSystemUtils.ts:199-237` at cb99402). Its lack of network code rests on a pattern search, at snippet depth;
  - Block ai-rules has no option, include or fetch for rules from another repository; its whole CLI and config reference was read at b2c1cd1. Its never fetching over the network is at snippet depth. `generate` deletes a hand-written `CLAUDE.md` or `AGENTS.md`.
- **Superpowers'** SessionStart hook injects `using-superpowers` on startup, clear and compact. *Verified in source* (`hooks/hooks.json`, `hooks/session-start` at 22f0b46).
- **LID's `/update-lid`** appends an unmarked block found by literal strings and proposes each drift for confirmation. *Verified in source* (`.claude/skills/update-lid/SKILL.md:12-51, 76-85, 161-179` at v1.4.7).
- **Claude Code** (all *docs only*):
  - unconditional `.claude/rules/` files load at launch with `.claude/CLAUDE.md`'s priority (memory.md 168-263);
  - it reads `AGENTS.md` natively from v2.1.277 only when no `CLAUDE.md` counts (memory.md 353-381), which updates the reading in [the agent-reference-clones note](2026-11-06-agent-reference-clones.md);
  - conflicting instructions have no defined precedence (memory.md 92, 284);
  - SessionStart context is capped at 10,000 characters per string and isn't passed to subagents (hooks.md 1102-1106; sub-agents.md 1134-1160);
  - project-root `CLAUDE.md` and unscoped rules are re-injected from disk after compaction (context-window.md 64, 79);
  - subagents load project rules, except the built-in Explore, Plan and web-fetch agents and any with `omitClaudeMd` (sub-agents.md 1142, 1147);
  - a repo's `.claude/settings.json` hooks don't run in a project's cloud threads (claude-projects.md 385) or in multi-repository sessions (settings.md 348); Claude Tag sessions don't run server-managed hooks (cloud-environments.md 480).
- **Licenses.** Every license named in the candidates table was compared with GitHub's canonical text (`gh api licenses/<id>`). Two differ from the standard text:
  - BMAD-METHOD adds a trademark notice;
  - canons and rulebook omit Apache-2.0's appendix, which is no added term.

Could not verify:
- Whether a rule file installed after launch by a SessionStart hook is in context on the first turn of a cloud session. The docs give a re-scan for skills only (`reloadSkills`); it needs a live cloud test. The verdict doesn't depend on it, since its file is committed.
- Whether a repo's root `.claude/rules/` file loads at launch in a multi-repository cloud session, which starts above the clones; the docs suggest it loads on demand (settings.md 348; memory.md 148, 192). It needs a live test, and holds for every candidate that writes root files.
- Whether a skills-dir plugin or a repo's `outputStyle` applies in cloud sessions.
- For APM install's link route to overrides (docs only, untested): whether a templated copier `_exclude` or a conditional name drops a symlink when `_preserve_symlinks` is on; whether APM install's whole-package delivery survives the unread package-type question (its fallback, per-file entries, is verified); and whether the unlinked copy under `.config/<template>/` loads on demand. For its per-file route: whether Renovate's apm manager can parse a manifest holding Jinja.
- For APM install's per-file override: whether `apm audit --ci`'s orphan check flags lock entries for rules a switch dropped; whether Renovate's apm manager bumps object-form entries (its docs cover the string form only); and whether APM compile folds in single-file dependencies.
- Whether APM's manifest parser handles four top-level keys its schema doc doesn't describe (`default_host`, `allowExecutables`, `executables`, `lifecycle`; `src/apm_cli/models/apm_package.py:281-315` at 787a97c). This leaves "no install-time exclude for one instruction of a package" at snippet depth.
- Repos still unreachable after a second request on 2026-12-06: LXAgents-MCP/shared-instruction, lssm-tech/contractspec (npm's repository for agentpacks) and jpereiramp/devquay (npm's repository for @devquay/cli).
- The npm package agent-install (about 21.8M monthly downloads, no repository field) was not opened; it may be a lookalike.
- APM releases 0.36 to 0.39.4 were read through their changelog and the files bearing on compile, not in full.
- Third-party hands-on comparisons that report ai-rulez keeping a child repo's edits and rulesync overwriting them were read in issue text only: [Styleefi/atom#58](https://github.com/Styleefi/atom/issues/58), [BSH2409/hunkyard#92](https://github.com/BSH2409/hunkyard/issues/92).

## Papers

What the papers say about the verdict:
All of these are preprints or small studies, so they are reported findings, not settled results.
- **Rules that load by themselves get used; optional loading doesn't.**
  - [Cortex](https://arxiv.org/html/2610.14216) reports always-on skill candidates opened in none of 198 runs while auto-loaded rules did the work.
  - [Skill-Use](https://arxiv.org/html/2608.04828) reports some models triggering the relevant skill on about a third of tasks.
  - [Delivery, Not Storage](https://arxiv.org/html/2607.20972) reports no voluntary memory calls in 114 turns.
- **Loaded is not the same as followed.**
  - [Do Coding Agents Follow AGENTS.md?](https://arxiv.org/html/2611.04367) reports compliance with one checkable policy varying by model and by wording. For Claude Code with opus-5: 78% prescriptive, 64% conditional. For sonnet-5: 72% prescriptive, 36% conditional, 17% prohibitive. Conditional wording does worse across the models, and the best style differs by model.
  - [Harness-IF](https://arxiv.org/pdf/2608.11727) reports rules that go against a model's habits followed 3.6-7.4 points less often. Under conflict, project files and the system prompt rank ahead of skill descriptions.
- **Following costs, and length doesn't seem to matter.**
  - [Evaluating AGENTS.md](https://arxiv.org/html/2602.11988) reports about 20% more inference with no gain in success. It puts the cost down to agents following the instructions (more tests and exploration), and found no clear effect of file length.
  - [Instruction Adherence in Coding Agent Configuration Files](https://arxiv.org/abs/2605.10039)'s abstract reports no effect of file size, position, single versus split files, or adjacent contradictions on compliance.

  So the papers favour neither a short core nor a long one, and they point both ways on pointers to skills. Optional loading is unreliable (above). But [Skill Blocks](https://arxiv.org/abs/2608.14943) and [Shortening agent skills leaves LLM agent cost unchanged](https://arxiv.org/abs/2607.03048) report little cost from loading short procedures every turn, while [SkillJuror](https://arxiv.org/abs/2606.11543) and [Acquiring and Verifying Repository Norms](https://arxiv.org/html/2610.07757) report gains from a concise entry pointing to detail. What goes in the always-loaded file is for AD-372 to settle.
  - Rules that must hold stay with deterministic checks, as [the enforcement decision](../decisions/enforcement-model.md) already says.
  - A pointer to a skill, if kept, works best written as a directive at a named step.
- **Parallel files diverge.**
  - [Context Clash](https://arxiv.org/abs/2612.00485)'s abstract reports conflicts between parallel instruction files in about one repo in five.
  - [Toward an Evidence-Based Template for Agent Instruction Files](https://arxiv.org/abs/2611.02383)'s abstract reports divergent guidance in 16% of corresponding sections.
  - [From Registry to Repository](https://arxiv.org/abs/2607.00911)'s abstract reports that copied skills are rarely re-synced.

  That favours one source copied mechanically, which the blend's sync piece is.

Papers' claims are paraphrased; every claim is *paper-reported*. Reading used Semantic Scholar's recommendations among other sources.

| Paper | Read state | Evidence strength | Review status | Class | Claim (tag) |
|---|---|---|---|---|---|
| [Evaluating AGENTS.md](https://arxiv.org/html/2602.11988) | read in full | experiment | preprint | borrow ideas | Always-loaded context files didn't change task success but raised steps and inference cost by about 20%; agents did follow instructions in them, such as named tools (paper-reported) |
| [Do Context Files Help Coding Agents?](https://arxiv.org/html/2607.27250) | read in full | experiment | peer-reviewed | borrow ideas | Always-on versus on-demand delivery of `AGENTS.md` on Claude Code and Codex showed no detectable correctness effect in an underpowered ablation (paper-reported) |
| [Do Coding Agents Follow AGENTS.md?](https://arxiv.org/html/2611.04367) | read in full | experiment | preprint | borrow ideas | One checkable policy was followed 64-78% of the time by Claude Code with opus-5 and as low as 17% with sonnet-5; conditional and prohibitive wordings did worst (paper-reported) |
| [What Open-Source Projects Tell Their Coding Agents](https://arxiv.org/html/2610.31715) | read in part (sections 1-7, Appendix A.1.1-A.1.5, A.4-A.6) | observational study | preprint | borrow ideas | Where both exist, `CLAUDE.md` defers to `AGENTS.md` (symlink or `@AGENTS.md`) in 1,540 repos versus 182 the reverse; tools write delimited blocks into `AGENTS.md` (paper-reported) |
| [On the Use of Agentic Coding Manifests](https://arxiv.org/html/2509.14744) | read in full | observational study | peer-reviewed | reject | Describes 253 `CLAUDE.md` files; workflow rules in 37%; nothing on distribution or compliance (paper-reported) |
| [Acquiring and Verifying Repository Norms for Coding Agents](https://arxiv.org/html/2610.07757) | read in full | experiment | preprint | borrow ideas | A verified norm package with an entry file and pages indexed by path raised norm compliance over raw context files (paper-reported) |
| [Knowledge Activation](https://arxiv.org/html/2603.14805) | read in part (abstract, 1.3-1.4, 4.2-4.4, 6, 8.2, 8.7, 9.3-9.7) | observational study | preprint | borrow ideas | One enterprise distributed 87 skills through an internal plugin marketplace with one canonical `AGENTS.md`; installed copies went stale (paper-reported) |
| [Progressive Disclosure for LLM-Maintained Wiki KBs](https://arxiv.org/html/2607.04576) | read in full | experiment | preprint | borrow ideas | A capable agent never loaded a large index; per-page summaries plus retrieval cut cost 30-34% (paper-reported) |
| [Is Progressive Disclosure All You Need?](https://arxiv.org/html/2607.17598) | read in full | experiment | peer-reviewed | borrow ideas | A skills pack helps weak navigators and matters at library scale, not for one small corpus with a strong agent (paper-reported) |
| [Report: Progressive Disclosure of Agent Skills](https://arxiv.org/html/2609.35692) | read in full | weak experiment | preprint | reject | Small Qwen models; eager loading degrades skill retrieval as libraries grow; little bearing on a short core (paper-reported) |
| [Configuration Smells in AGENTS.md Files](https://arxiv.org/html/2606.15828) | read in full | observational study | peer-reviewed | borrow ideas | 91 of 100 popular repos show a smell, context bloat in 42% (paper-reported) |
| [Harness-IF](https://arxiv.org/pdf/2608.11727) | read in part (abstract, 1, 3.1, 4.4-4.5, 6) | experiment | preprint | borrow ideas | Rule accuracy 72-86%, 3.6-7.4 points lower on rules against a model's habits; project files and the system prompt beat skill descriptions in conflicts (paper-reported) |
| [Cortex](https://arxiv.org/html/2610.14216) | read in part (abstract, 2, 5.2) | weak experiment | preprint | borrow ideas | On Claude Code, always-on skill candidates were opened 0 of 198 times and path-gated ones 28 of 66, while auto-loaded rules did the work (paper-reported) |
| [Skill-Use](https://arxiv.org/html/2608.04828) | read in part (abstract, 4.2-4.7) | experiment | preprint | borrow ideas | Some models trigger the relevant skill on about a third of tasks; preloading a skill raises triggering (paper-reported) |
| [One Skill Too Many](https://arxiv.org/html/2610.11647) | read in part (2.1, 4.3, 4.4 end, 5, 6) | experiment | preprint | borrow ideas | In Claude Code a personal skill overrides a same-named project skill; a pre-tool hook restored the intended one (paper-reported) |
| [Delivery, Not Storage](https://arxiv.org/html/2607.20972) | read in part (abstract, 1-5.3) | weak experiment | preprint | borrow ideas | An agent made 0 voluntary memory calls in 114 turns, while hook-delivered guidance arrived every time (paper-reported) |
| [Skill Roulette](https://arxiv.org/html/2611.23266) | read in part (abstract, 1, 2, 3.5, 3.6.5-3.6.6) | untested proposal | preprint | borrow ideas | A registered protocol to measure skill invocation rates and the effect of instruction pressure; no results yet (paper-reported) |
| [Lessons Outlive Their Failures](https://arxiv.org/html/2610.32578) | read in part (abstract, 1, 3, 5.1, 6) | observational study | preprint | borrow ideas | One shared harness (`AGENTS.md`, a session-start hook, skills, guard hooks) across three runtimes; stale documentation caused most logged failures (paper-reported) |
| [Skilldex](https://arxiv.org/html/2604.16911) | read in part (abstract, II-A, IV) | untested proposal | preprint | reject | Its shared scopes live in the home directory, absent from a cloud clone (paper-reported) |
| [Instruction Adherence in Coding Agent Configuration Files](https://arxiv.org/abs/2605.10039) | abstract only | experiment | preprint | borrow ideas | The abstract reports no detectable effect of file size, position, single versus split files, or adjacent contradictions on compliance with a trivial rule (paper-reported) |
| [Guardrails Beat Guidance](https://arxiv.org/abs/2604.11088) | abstract only | experiment | preprint | borrow ideas | The abstract reports random rules helping as much as curated ones, with negative constraints the beneficial kind (paper-reported) |
| [Do They Do as They Are Told?](https://arxiv.org/abs/2611.13709) | abstract only | observational study | preprint | borrow ideas | The abstract reports instructions split between always followed and never followed, by category (paper-reported) |
| [When 'Do Not' Is Not Deny](https://arxiv.org/abs/2608.23550) | abstract only | observational study | preprint | borrow ideas | The abstract reports only 4-16% of `CLAUDE.md` security rules having a matching built-in control (paper-reported) |
| [One Skill Takes Over](https://arxiv.org/abs/2610.25064) | abstract only | experiment | preprint | borrow ideas | The abstract reports rules followed 93-99% alone but 61-62% beside a same-job skill, unfixed by stating priority (paper-reported) |
| [Skill Blocks](https://arxiv.org/abs/2608.14943) | abstract only | experiment | preprint | borrow ideas | The abstract reports little saving from conditional loading when procedures are short and needed every turn (paper-reported) |
| [Shortening agent skills leaves LLM agent cost unchanged](https://arxiv.org/abs/2607.03048) | abstract only | experiment | preprint | borrow ideas | The abstract reports cost unchanged by shortening skills, since they are a small, cached part of context (paper-reported) |
| [SkillJuror](https://arxiv.org/abs/2606.11543) | abstract only | experiment | preprint | borrow ideas | The abstract reports a concise root pointing to resources raising verifier-passing trials by 4.1% over a flat skill (paper-reported) |
| [On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents](https://arxiv.org/abs/2601.20404) | abstract only | experiment | preprint | borrow ideas | The abstract reports `AGENTS.md` presence with 29% lower median runtime for Codex (paper-reported) |
| [Agent READMEs](https://arxiv.org/abs/2511.12884) | abstract only | observational study | peer-reviewed | reject | The abstract reports context files evolving like configuration code; nothing on distribution (paper-reported) |
| [Configuring Agentic AI Coding Tools](https://doi.org/10.1145/3805760.3814887) | abstract only | observational study | peer-reviewed | borrow ideas | The abstract reports context files dominating across 2,853 repos and `AGENTS.md` emerging as the cross-tool standard (paper-reported) |
| [Toward an Evidence-Based Template for Agent Instruction Files](https://arxiv.org/abs/2611.02383) | abstract only | observational study | preprint | borrow ideas | The abstract reports 16% of corresponding sections across parallel formats giving divergent guidance (paper-reported) |
| [Context Clash](https://arxiv.org/abs/2612.00485) | abstract only | observational study | preprint | borrow ideas | The abstract reports cross-tool instruction conflicts in about one eligible repo in five (paper-reported) |
| [One Repository, Multiple Instruction Files](https://doi.org/10.5281/zenodo.21715434) | abstract only | observational study | unreviewed report | borrow ideas | The abstract reports divergence in 12.7% of file pairs, and separates pointer files from independent bodies (paper-reported) |
| [When Instruction Files Go Stale](https://arxiv.org/abs/2611.09802) | abstract only | experiment | preprint | borrow ideas | The abstract reports agents following stale instruction-file guidance, at extra cost (paper-reported) |
| [Stale Instruction Files Override the Code](https://arxiv.org/abs/2610.30571) | abstract only | experiment | preprint | borrow ideas | The abstract reports one precedence sentence raising code-following from 4% to 91% (paper-reported) |
| [A First Look at Coding Agents' Compliance with AI Contribution Rules](https://arxiv.org/abs/2607.26819) | abstract only | experiment | preprint | borrow ideas | The abstract reports agents almost never fetching rules that aren't already in context (paper-reported) |
| [Markdown Is Not a Firewall](https://arxiv.org/abs/2611.27112) | abstract only | experiment | preprint | borrow ideas | The abstract reports one rules file failing to act as a control across four agents (paper-reported) |
| [Beyond Prompts: Runtime Contracts for Coding Agents](https://arxiv.org/abs/2611.19549) | abstract only | experiment | preprint | borrow ideas | The abstract reports enforced contracts preventing violations that prompted rules let through (paper-reported) |
| [ContextCov](https://arxiv.org/abs/2603.00822) | abstract only | experiment | preprint | borrow ideas | The abstract reports constraints compiled to checks raising compliance from 67% to 88% (paper-reported) |
| [Why Does CLAUDE.md Keep Growing?](https://arxiv.org/abs/2608.11095) | abstract only | experiment | preprint | borrow ideas | The abstract reports instruction files growing nearly monotonically (paper-reported) |
| [From Registry to Repository](https://arxiv.org/abs/2607.00911) | abstract only | observational study | preprint | borrow ideas | The abstract reports reused skills being copied once and rarely re-synced (paper-reported) |
| [On the Maintenance and Co-evolution of Agent Plugins](https://arxiv.org/abs/2608.28497) | abstract only | observational study | preprint | reject | The abstract reports growth of Claude Code plugin marketplaces; no bearing on in-repo delivery (paper-reported) |
| [Packaged, But Not Portable](https://arxiv.org/abs/2609.23809) | abstract only | observational study | preprint | reject | The abstract reports few plugin bundles conforming to the plugin standard, and name clashes with no precedence (paper-reported) |
| [Shared Organizational Memory for Enterprise Coding Agents](https://arxiv.org/abs/2608.00122) | abstract only | untested proposal | preprint | reject | The abstract describes a retrieval system for shared lessons, not default guidance (paper-reported) |
| [Codified Context](https://arxiv.org/abs/2602.20478) | abstract only | observational study | preprint | reject | The abstract reports one codebase's hot-memory constitution plus on-demand specs (paper-reported) |
| [The Repository as Coordination Layer](https://doi.org/10.5281/zenodo.21822055) | abstract only | qualitative study | unreviewed report | reject | The abstract reports two agents governing 21 projects through one synced repo, self-reported (paper-reported) |
| [Toward Instructions-as-Code](https://arxiv.org/abs/2606.13449) | abstract only | observational study | peer-reviewed | reject | The abstract reports no consistent change in merge rates after adding instruction files (paper-reported) |
| [OctoBench](https://aclanthology.org/2026.acl-long.269.pdf) | abstract only | experiment | peer-reviewed | reject | The abstract reports a gap between solving tasks and following persistent scaffold instructions (paper-reported) |
| [Rule Taxonomy and Evolution in AI IDEs](https://arxiv.org/abs/2606.12231) | abstract only | observational study | preprint | reject | The abstract reports rule files holding mostly low-level workflow and formatting rules (paper-reported) |
| [Probe-and-Refine Tuning of Repository Guidance](https://arxiv.org/abs/2606.20512) | abstract only | experiment | preprint | reject | The abstract reports tuned guidance raising resolve rate; about producing guidance, not delivering it (paper-reported) |
| [Self-Improving AI Coding Agents Through Accumulated Behavioral Rules](https://arxiv.org/abs/2607.13091) | abstract only | observational study | preprint | reject | The abstract reports review comments codified into a versioned instruction file (paper-reported) |
| [Many-Tier Instruction Hierarchy in LLM Agents](https://arxiv.org/abs/2604.09443) | abstract only | experiment | preprint | borrow ideas | The abstract reports agents struggling to follow the highest-privilege of many conflicting sources (paper-reported) |
| [Skill Availability and Presentation Granularity](https://arxiv.org/abs/2605.31408) | abstract only | experiment | preprint | reject | The abstract reports having a skill matters more than its presentation (paper-reported) |
| [RigorBench](https://arxiv.org/abs/2606.22678) | abstract only | experiment | preprint | reject | The abstract reports process-discipline packs improving process scores; about content, not delivery (paper-reported) |
| [Zoro](https://doi.org/10.1145/3830398.3830629) | abstract only | experiment | peer-reviewed | borrow ideas | The abstract reports rules injected into the plan with proof of following beating passive rule files (paper-reported) |
| [TellOnce](https://arxiv.org/abs/2606.13174) | abstract only | experiment | preprint | reject | The abstract reports turning corrections into scoped rules with checks; about learning rules, not distributing them (paper-reported) |
| [From Agent Behaviour to Agent-Friendly Documentation](https://arxiv.org/abs/2608.20195) | abstract only | observational study | preprint | reject | The abstract reports instruction files as most of agents' documentation reads (paper-reported) |

Paper artifacts:
- MIT, exact match: [Skilldex](https://github.com/Pandemonium-Research/Skilldex), [Cortex](https://github.com/samugit83/cortex), [context-files-coding-agents](https://github.com/codeprakhar25/context-files-coding-agents) and [tellonce](https://github.com/YujunZhou/tellonce).
- No license file: [RepoNorm](https://github.com/SYSUSELab/RepoNorm), [conflict](https://github.com/ltroin/conflict), [Skill-Use-Bench](https://github.com/JinyiHan99/Skill-Use-Bench) and [skill-juror](https://github.com/zhiyuchen-ai/skill-juror).

None is a delivery mechanism.

Not read in full, though open copies exist on arXiv:
- [Instruction Adherence in Coding Agent Configuration Files](https://arxiv.org/abs/2605.10039)
- [Guardrails Beat Guidance](https://arxiv.org/abs/2604.11088)
- [One Skill Takes Over](https://arxiv.org/abs/2610.25064)
- [A First Look at Coding Agents' Compliance with AI Contribution Rules](https://arxiv.org/abs/2607.26819)
- [Stale Instruction Files Override the Code](https://arxiv.org/abs/2610.30571)

Found by title only and not classified: [Skill Issue: Lessons from Optimizing Repository SKILLs](https://arxiv.org/abs/2609.12742), and Hierarchical Skill Resolution (no link found; Zenodo DOI 10.5281/zenodo.20619456).

## Worth retrieving manually

None. Every abstract-only paper that bears on the verdict has an open arXiv copy. The two with only a publisher DOI, [Configuring Agentic AI Coding Tools](https://doi.org/10.1145/3805760.3814887) and [Zoro](https://doi.org/10.1145/3830398.3830629), don't bear on a hard criterion; Zoro's preprint is open on arXiv (2604.15625).

## Coverage ledger

| Route | State | Queries or reason |
|---|---|---|
| The stack itself | searched | Claude Code 2.1.337 docs (memory, skills, plugins/components, plugins/loading, plugins/org, hooks, settings, output-styles, cloud-environments, sub-agents, and in review context-window and claude-projects); APM v0.35.1 source and docs, v0.39.4 changelog and compile files; copier docs (updating, configuring); Renovate copier and apm managers; LID 1.4.7 `linked-intent-dev` and `update-lid`; agents.md spec |
| Earlier notes and decisions | searched | `docs/prior-art/`, `docs/decisions/` for AGENTS.md, CLAUDE.md, SessionStart, managed settings, instruction file, and every serious candidate's name after the rounds |
| GitHub repository search | searched | 27 round-1 wordings, each by stars and by `pushed:>2025-12-06` sorted by update ("agents.md sync", "agent rules sync", "AI rules manager", "claude.md generator", "cursor rules sync", "shared agent instructions", "agent instructions package", "rules across repos", "context file manager", "prompt rules distribution", "copilot instructions sync", "copier template agents", "instructions sync repos", "agent config sync", "sessionstart hook", "rules mcp server", "agent package manager", "spec-driven development" and others); later rounds by stars ("dotagents", "rule layers", "team ai rules", "org agent instructions", "managed section", "shared ai-rulez", "managed block agents", "agent rules lockfile", "file sync action" and others) |
| GitHub topics | searched | Lookups: agents-md, claude-md, cursor-rules, ai-rules, copilot-instructions, agent-rules, context-engineering, rules-sync, then candidate names (ruler, rulesync, openspec, spec-kit, apm, agentsmesh, superpowers, agentsync, dotagents, ai-rulez, harnesspm, grimoire). Searches of each fitting variant both ways (topic:agents-md, topic:agent-rules, topic:claude-md, topic:rulesync, topic:spec-kit and others) |
| GitHub topics for agent skills | searched | topic:claude-code-plugin rules, topic:agent-skills workflow, topic:claude-skills workflow, topic:mcp-server rules (both sorts) |
| GitHub code search | searched | One name per query: "SessionStart" in hooks.json, "additionalContext", "rulesync", "intellectronica/ruler", "agentsmesh", "apm:start", "SPECKIT START", "OPENSPEC:START", "ruler apply", "dallay/agentsync", "ai-rulez", "harnesspm", "grimoire", `@node_modules` in CLAUDE.md |
| GitLab search | searched | 10 queries (agents.md, agent rules, ai rules sync, shared conventions and others); topic=ai-rules |
| Codeberg search | excluded | Blocks scripted clients; searched through general web search instead (`site:codeberg.org` honored on the first query: only repos symlinking their own rule files) |
| npm | searched | 20 round-1 queries ("agents.md", "claude.md", "ai rules sync", "cursor rules", "agent rules", "copilot instructions", "coding agent instructions", "claude code plugin" and others), then seeded ones ("managed section agents", "agent instructions lockfile", "harness rules package") |
| PyPI | searched | Through general web search (`site:pypi.org`, honored): "agents.md", "claude rules sync", "ai coding rules"; JSON API for known names |
| crates.io | searched | 10 API queries; crate `agentsmd` read for repository and license |
| lib.rs | excluded | No Rust need |
| Language registries | excluded | The need names no language |
| libraries.io | excluded | The need names no package ecosystem and isn't a Python need; its key isn't set either |
| Homebrew formulae | searched | One alternation of synonyms over `formula.json` (agents.md, claude, cursor rules, ai rules, agent instructions, copilot instructions, prompt rules, context file) |
| nixpkgs | excluded | Condition unmet: no brotli decompressor installed |
| LibHunt | searched | Alternatives pages for rulesync, Ruler and Superpowers |
| AUR | searched | 8 exact phrases (ruler, rulesync, cursor rules and others) |
| ecosyste.ms | searched | 8 keywords (agents-md, claude-code, cursor-rules, ai-rules, agents and others) |
| Cross-language equivalents | searched | "ai-rulez for python", "rulesync rust alternative"; found only per-repo generators |
| Awesome lists | searched | "awesome agents-md", "awesome claude code", "awesome cursor rules", "awesome ai coding rules"; read hesreallyhim/awesome-claude-code, Ischca/awesome-agents-md, ItamarZand88/awesome-agent-conventions, alihesari's list and others; code search for lists naming serious candidates |
| Awesome lists for agent skills | searched | Covered by the Claude Code and agents-md lists above |
| alternativeto.net | excluded | Challenges automated clients; "alternatives to" ai-rulez, rulesync, harnesspm, grimoire searched on the web instead |
| General web search | searched | About 30 queries over rounds 1-7 ("share AGENTS.md across repositories", "sync CLAUDE.md across repos", "organization-wide coding agent instructions", "AGENTS.md include another file", "copier template AGENTS.md update", "Renovate update shared agent instructions", comparisons "rulesync vs ruler", "ai-rulez vs rulesync" and others) |
| Hosted services | searched | GitHub Copilot organization and repository instructions (docs.github.com article API), Cursor Team Rules, Codex `AGENTS.md`, Windsurf rules (snippet only: its `.md` URL served HTML), Gemini CLI imports, Claude Code managed `CLAUDE.md` (snippet from this route; its docs were read in full on the stack route) |
| Skill directories | searched | skills.sh: 7 queries |
| Claude Code plugin marketplaces | searched | `claude-plugins-official` marketplace.json grepped for rules, instructions, workflow, process, guidelines, standards, conventions |
| Anthropic's skills repo | searched | All 19 skills listed; none ships always-on guidance |
| MCP Registry | searched | 9 one-word queries (rules, guidelines, instructions, conventions, standards and others) |
| PulseMCP | excluded | Its robots.txt has a second `User-agent: *` group that disallows `/` and allows search only for a fixed list of terms, none of them fitting |
| aitoolnet.com | searched | Sitemap slugs grepped for rules, agents-md, claude-md, cursor-rules, instructions, context; only Superpowers matched |
| arXiv | searched | Through the harvester (17 queries over three rounds, such as `all:"AGENTS.md" AND all:compliance`, `all:"context files" AND all:agents`, `all:"agent skills" AND all:disclosure`, and newest cs.SE preprints); round 1 rate-limited, rerun in round 2 |
| OpenAlex | searched | Through the harvester: searches, citations, references and related works of the seed papers (29 queries) |
| Semantic Scholar | searched | Recommendations from the seed papers and exact-title lookups (18) |
| OpenAIRE | searched | 6 queries; the `/graph/v1` endpoint answered 405, so `/graph/v2` was used |
| papers.cool | searched | 8 queries |
| Hugging Face papers | searched | 6 queries |
| Zenodo | excluded | No paper's replication package was needed; Zenodo reports found through OpenAlex are listed as papers |
| Crossref | excluded | Not a classic software-engineering approach question |
| Europe PMC | excluded | Not a life-science need |
| Venue program pages | excluded | No known venue and year to read |

## Snowball rounds

- **Round 1.** Each route's own searches, with each route group's own seeded follow-ups. It found:
  - the native mechanisms (copier rule file, imports, SessionStart hook, APM install and compile, LID's block);
  - [rulesync](https://github.com/dyoshikawa/rulesync), [ai-rulez](https://github.com/Goldziher/ai-rulez), [Ruler](https://github.com/intellectronica/ruler), [harnesspm](https://github.com/tenphi/harnesspm), [agents-md-sync](https://github.com/trick77/agents-md-sync), [Superpowers](https://github.com/obra/superpowers), [conventions](https://github.com/guhilling/conventions), [agent-harness](https://github.com/Marius-Juston/agent-harness), [aicers/agent-instructions](https://github.com/aicers/agent-instructions), [nooblearn2code conventions](https://gitlab.com/nooblearn2code/shared-libraries/conventions), [grimoire](https://github.com/grimoire-rs/grimoire), [AgentsMesh](https://github.com/sampleXbro/agentsmesh), [Block ai-rules](https://github.com/block/ai-rules), [Spec Kit](https://github.com/github/spec-kit), [OpenSpec](https://github.com/Fission-AI/OpenSpec), [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) and the per-repo generators;
  - 57 papers.
- **Rounds 2-5,** seeded across routes by round 1's candidates. They added:
  - [canons](https://github.com/canons-dev/canons), [xberg-io/agent-conventions](https://github.com/xberg-io/agent-conventions) (an ai-rulez deployment), [agenteq](https://github.com/sunchayn/agenteq), [Repo Workflow](https://github.com/avalla/repo-workflow), [AI Dev Governance](https://github.com/cms-pm/ai-dev-governance), [rulebook](https://github.com/hivellm/rulebook), [Lisa](https://github.com/CodySwannGT/lisa), [ccc](https://github.com/Jerome1337/ccc), [AVM managed files](https://github.com/Azure/azure-verified-modules-managed-files) and [Blackout Secure Managed File Sync](https://github.com/blackoutsecure/bos-managed-file-sync-action);
  - two hands-on comparisons in issue threads.
- **Round 6** added [@ryusenkei/conventions](https://github.com/ryusenkei-inc/toolkit/tree/main/packages/conventions), [dev-agents-sync](https://www.npmjs.com/package/@dalzoubi/dev-agents-sync) (UNLICENSED), [agent-shared](https://github.com/cardene777/agent-shared) (a managed rules block in `AGENTS.md`) and [AGENTS.lock](https://github.com/luml-ai/AGENTS.lock) (a lockfile-driven package manager).
- **Round 7** added no new serious candidate, so the search stopped there, below the cap of 10.

## Refresh trigger

Search again on any of these:
- AD-372 accepting a per-consumer install-and-commit step on update branches, with the link route's override costs; or the harness running repo hooks in every session type. Either removes APM install's main cost against the blend.
- AD-372 reads common use 3 as overriding any shared rule by name (reading (b)). The generators then move up, rulesync first.
- The stack moves APM past 0.35.1. 0.38.0 changed how Claude instructions compile.
- A second template layer needs the same guidance.
- AD-372 holds HLD tenet 9 for all agents. The base then moves to APM compile with a managed section (Gap comparison), and this note's ranking should be checked again.
- Other agents become a hard requirement.
