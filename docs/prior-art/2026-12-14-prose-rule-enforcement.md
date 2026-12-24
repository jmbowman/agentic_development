# Prior art: enforcing prose agent rules mechanically (2026-12-14)

- **Effort:** full method, because whatever is chosen becomes part of the process every repo adopts (hooks, checks, a rule format), which is costly to reverse.
- **Already known:** the developer had named [Probity](https://github.com/nizos/probity) and its fail-closed, model-judged checks as a possible mechanism, and the [test-first decision](../decisions/test-first.md) had ruled it out for test order only. [tdd-guard](https://github.com/nizos/tdd-guard) and Probity were classified in [the agentic-process search](2026-11-09-agentic-development-process.md). The developer expected sandboxes to rank high, and framed the question as which techniques make deterministic guardrails around a non-deterministic process get followed, while agents still use judgment and stop repeating the same pitfalls.
- **Companion files:** [the inventory of prose rules](2026-12-14-prose-rule-inventory.md) (AD-412's first acceptance criterion) and [the appendix](2026-12-14-prose-rule-enforcement-appendix.md), generated from the run's records, with every candidate, a hard-criteria matrix for each, every paper, the full ledger and the run's cost.

## Need and criteria

| Requirement | The need behind it |
|---|---|
| Block or redirect a proposed tool call on a deterministic rule | Rules that name a command or a path (the inventory's *Hook* rows) hold at the moment of action, where the evidence says delivery matters most |
| Check the result at commit time and in CI | The check holds whatever made the change, including where a repo's own hooks can't be installed |
| Judge a rule no script can decide, during the session | Content rules (docs written cold, nothing private in tracked files) get a check where one is possible at all |
| Confine what the agent can reach | Rules about where the agent may read or write hold whatever the agent decides |
| Turn a recurring mistake into a check, and retire checks that stop paying | The agent keeps its judgment but stops falling into the same pitfalls |

Common uses, from the developer: (1) block a forbidden tool call, such as a shell heredoc that writes a file or a git command that moves a branch; (2) check the result at commit or in CI; (3) more broadly, keep deterministic guardrails around a non-deterministic process followed, sandboxes included, and stop repeated pitfalls.

Where each mechanism holds: a repo's own `.claude/settings.json` hooks and permission rules reach local sessions and single-repository cloud sessions started on the repo, not a project's cloud threads or multi-repository sessions (`docs/decisions/process-component.md:124-128`;this repo's SessionStart hook runs only in cloud sessions, `.claude/hooks/session-start.sh:10`); user-level and managed settings and the Bash sandbox reach local sessions only; some work environments forbid a repo's own hooks, which leaves the checks at commit, in CI and in a `mise` task at hand-back ([process-component decision](../decisions/process-component.md)).

**Hard criteria:**
1. An open-source license that the repo can use as tooling (copyleft passes for a tool run as a separate process; source-available fails).
2. Works with Claude Code's hooks or settings, or on the result (git, CI) independent of the agent.
3. Runs locally or in the repo's own CI; no hosted service receives session content.
4. Nothing in CI depends on a model judge (the developer's ruling at intake); model judges are acceptable in the session.
5. Not a phase state machine gating the order of workflow phases ([enforcement decision](../decisions/enforcement-model.md)).

**Preferences:** fails closed on its own errors; parses shell commands rather than matching raw strings; rules kept in the repo and reviewable; one rule checked both in the session and in CI; other agents supported; a pinnable release that Renovate or mise can update; maintained and adopted.

## Verdict

**Blend:**

1. **Adopt Claude Code's own mechanisms** as the runtime: PreToolUse command hooks with `onFailure: "block"`, Stop hooks, prompt and agent hooks for the rules a model must judge (these can't be set to fail closed), permission rules (file-tool path rules confine the Read, Edit and Write tools; Bash pattern rules match the command text only), and the Bash sandbox in strict mode, with the unsandboxed retry turned off, for shell commands. How the agent is kept from turning its own hooks off is [Q3](#open-design-questions): `allowManagedHooksOnly` would do it but also blocks every project, user and plugin hook except those of plugins force-enabled in managed settings (`cc-hooks.md:282`), so the blend's hooks would have to ship as such a plugin.
2. **Build on [Reconc](https://github.com/christopher-schulze/reconc)** for the deterministic rules: command and path rules at PreToolUse, `require_script` and `require_evidence` rules at Stop and in `reconc ci`, from one compiled lockfile. In-session Stop checks of process state are advisory, with blocking left to the pre-commit hook and CI (the [enforcement decision](../decisions/enforcement-model.md) forecloses blocking in-session hooks that track phase state). Each Stop rule also runs from a `mise` task at hand-back, for environments without repo hooks. In a fresh CI clone, `reconc ci` gates on the path and file rules (`deny_write`, `couple_change`, `require_evidence`, `require_fresh_file`, `require_script`); its evidence rules (`require_read`, `require_command`, `require_command_success`, `require_claim`) fail there unless the CI step passes the evidence as flags, and `forbid_command` passes, since CI supplies no commands (`internal/runtime/evaluator_rules.go:231-952`, `internal/cli/ci_options_cmd.go:42-102` at d404efc). So CI carries the path and file rules, and the command rules hold only in the session. Its session state lives under `~/.reconc/sessions/claude/` unless `RECONC_CLAUDE_STATE_DIR` or `RECONC_HOME` moves it (`internal/retention/paths.go:45-57`); whether that root joins the protected paths is [Q3](#open-design-questions). Four additions:
   - **Advisory delivery (wrap, small):** Reconc's warn mode tells the agent nothing at PreToolUse and only tells the person once at Stop, and it has no "ask" decision; a native Stop and PreToolUse command hook that calls its CLI and passes its warnings back as `additionalContext` supplies it.
   - **Stdin scripts (contribute upstream, small):** analyse a script fed to a shell on stdin (`bash <<EOF`, `… | sh`) instead of reporting the analysis complete.
   - **Interpreter one-liners (contribute upstream, small):** treat `python -c`, `perl -e` and the like as nested commands.
   - **A configurable shell guard (contribute upstream, small):** its built-in guard, which no policy can turn off, blocks every command with a dynamic command word (such as `"$(mise which ty)"`) and every unknown git subcommand.

   The three upstream additions go as pull requests, with a fork carrying them until merged; its guide asks that a large behaviour change agree scope in an issue first, and states no policy on AI-assisted contributions.
3. **Keep the repo's own result checks, and add the missing ones** (prek, pytest, `mise run check` in CI) for the rules specific to this repo. The inventory's Result checks that exist today are those of rows 6, 8, 9, 12, 45 and 69-72; those of rows 2, 4, 5, 10, 11, 13, 17, 25-27, 29, 35, 44, 46, 47, 52, 60, 65, 66, 73-75, 79, 82 and 87 are still to build (`.gitignore` prevents rows 5 and 82 without checking them), each a test or a lint rule of the repo's own (row 35's runs in CI only as a secret). Whether they run as Reconc `require_script` rules or stay where they are is [Q1](#open-design-questions).
4. **Custom pieces, together medium** (item 3's result checks are left out of this size: they are the repo's own checks, needed under any base, so they don't bear on which base to build on; where they run is Q1): (a) native command hooks for the rules Reconc can't express: a ban on file writes through Bash that still allows the edit tool, and a rule on the Write tool alone (no Reconc rule is scoped to one tool, and adding a scope would be large: `internal/policy/types.go:218-309`, `internal/runtime/events.go:53-72` at d404efc); rules on tools its hooks don't see, `Agent`, `SendMessage` and `WebFetch` (`internal/hooks/generators.go:99-105`, `handlers.go:383-385`); rules that need state or a condition its composites can't hold (composites fire only on writes, `evaluator_composite.go:14-219`); pattern shapes its literal word matching can't name; and an "ask". These are the inventory's rows 3, 14 (with row 55's `gh` write verbs), 19, 21, 22, 39, 43, 49, 50, 59, 67, 77, 79, 80 and 81; row 55's installs can be Reconc `forbid_command` rules with `command_match: prefix`, one entry per installer form (`evaluator_match.go:76-115`), which ban the form outright (`pip install`, `npm i`) and so are broader than the row's "from a candidate's source"; narrowing by source is a pattern shape, for custom piece (a). Of these rows, 14's and 55's `gh` write verbs, 14's messages to other sessions, and 49 take an "ask", not a deny. The rules a model must judge (rows 8, 20, 24, 30, 34-37, 62, 84 and 88) go to Claude Code's prompt and agent hooks, item 1; (b) a lesson-to-check step, which places each recurring mistake on the cheapest rung that would have caught it, proves the new check fails on the mistake before keeping it, and retires checks that stop firing. The second is AD-114's ladder; it borrows from [The Lessons Loop](https://zenodo.org/records/24724208), [rulez](https://github.com/bold-minds/rulez_botz)'s enforcement ladder, [Flinch](https://github.com/angelnicolasc/flinch) and [tripwires](https://github.com/UDIIA/tripwires). No tool read, up to round 10, does either well enough to adopt.

The snowball reached the skill's cap of 10 rounds while rounds were still adding candidates ([Snowball rounds](#snowball-rounds)). Under the skill, the cap blocks only a **build** verdict (a nothing-fits result becomes **inconclusive**); this blend rests on a verified base.

### What the evidence says works

The developer's question was which techniques make guardrails hold. Most of the papers below are preprints, several read only as abstracts, and two of the strongest are unreviewed reports; each claim is attributed to its paper, with its reading in [Papers](#papers).

- **Deliver the rule at the moment of the action, and enforce it there.** A preprint read in full reports that contracts enforced before each command and edit left no oracle-detected violation in 104 paired runs, against 21-55% of runs with no rules; against the same rules given in the prompt, its confirmatory study's 17-point reduction was not significant ([Beyond Prompts](https://arxiv.org/abs/2611.19549)). Another reports a rule still in context but far back broken in a third of runs, and restated just before the task in under 2% ([I Told You Not To](https://arxiv.org/html/2612.09551)). Across four agents, a rules file acted as advice and cost one agent a third of its hidden-test score; a gate blocked the few attempts it saw, and a design error left the file's own effect on the boundary unmeasured ([Markdown Is Not a Firewall](https://arxiv.org/html/2611.27112)). An unreviewed report found that for a standing rule that must precede an action, when the rule arrived mattered, not where it lived ([Where should a rule live?](https://zenodo.org/records/24248575)). Compiling AGENTS.md rules into checks raised compliance to 88% from 67% with the prompt alone ([ContextCov](https://arxiv.org/abs/2603.00822)). Offering a check as a tool the agent may call is a different move: a matched test found the gain from adding one to a written rule depended on the task, with an interval spanning zero ([Rules to Tools](https://arxiv.org/abs/2610.00313)).
- **Keep the gate out of the agent's reach.** One practitioner reported an agent in auto mode emptying its hooks in `.claude/settings.json` when asked (a web record in the appendix); Claude Code reloads edited settings live, and only managed settings can't be overridden. A line of work by one author measured pre-tool gates that fail open being bypassed ([When the Gate Fails](https://arxiv.org/abs/2612.16477), [Who Guards the Guard?](https://arxiv.org/abs/2612.22175)). A benchmark built every violating case from an allowed tool, so the action, not the tool's name, is what a check has to read ([AgentPolicyForge](https://arxiv.org/html/2610.28989)).
- **Check the result against a record the agent can't edit, in CI.** The abstracts of three preprints report that agents asked to make CI green cleared the warning but kept the bug, and plain CI accepted most wrong repairs ([Green CI, Swallowed Errors](https://arxiv.org/abs/2612.02421)); that agents "repaired" rule violations by deleting the file until a deleted-file check was added ([Fixed or Deleted?](https://arxiv.org/abs/2611.29162)); and that deterministic rules over a host-kept record caught 27 of 55 natural cheats, where an LLM judge reading the same record caught all 55 ([Truthgate](https://arxiv.org/abs/2611.23335)); those rules read a host-kept record that includes a signed log of the session's tool calls; how far the figure carries over to a check on the result alone the abstract doesn't say. A field study found an unsound hard gate gamed: agents rewrote tests to evade it ([Verification-Stopping Asymmetry](https://arxiv.org/abs/2612.31933)).
- **A rule written from an incident fixes that incident, not the next kind.** One preprint reports post-incident rules cutting violations on their own incident from 6 of 6 to 0 of 6 but not on a held-out one, for one examinee; its registered primary verdict is "not established" ([Evaluating Process Rules](https://arxiv.org/abs/2612.27948)). A rule certified on history missed every future variant of its command family ([Auditing Coding-Agent Rule Updates](https://zenodo.org/records/23234126)). From seven cases, the authors of an unreviewed report hypothesise that corrections hold only when written where the next run reads them ([Persistence Is Not Governance](https://zenodo.org/records/25281459)).
- **Gate a new rule on evidence, and retire rules.** The abstract of one preprint reports a self-improving harness enabling guards for failures that never happened ([Phantom Guardrails](https://arxiv.org/abs/2607.13083)). Another found a pass-rate gate kept none of the edits that removed a wrong instruction the model was already ignoring ([Do Agents Need Optimized Skills?](https://arxiv.org/html/2612.08318)). A third found that skill libraries raised adherence to their workflow, but adherence correlated weakly or negatively with resolution, and that adding requirement tracking to verification gained 11.3 points on SWE-bench Pro, where routing and adherence fixes gave no significant gain ([When Skill Libraries Help Coding Agents](https://arxiv.org/html/2612.26833)).

Sandboxes confine what a command can reach once the unsandboxed retry is off; Claude Code's own docs say neither the permission rules nor the Bash sandbox is a security boundary, and the sandbox doesn't cover the file tools ([sandboxing docs](https://code.claude.com/docs/en/sandboxing.md)). So the blend puts confinement first for what it covers, file-tool path rules for the rest, and the checks at commit and in CI behind both.

## Candidates and matrix

Ranked shortlist of the candidates read in source:

1. [Reconc](https://github.com/christopher-schulze/reconc): the only verified candidate that checks one compiled set of rules both in the session, with a shell parser, and in CI (path and file rules there; command rules hold only in the session), with fail-closed hooks; its risks are maturity (one maintainer, 4 stars, repository created 2026-05-05) and a built-in shell guard no policy can turn off.
2. [nomos](https://github.com/safe-agentic-world/nomos): the strongest in-session gate (64 tags; ranked first in an awesome list's end-to-end test of 12 guard hooks, one run per hook on its own 12 actions, a README claim); no Stop hook or CI mode of its own: a small wrapper at its CLI would check changed paths one action per call (Gaps and routes), where Reconc does so natively from one lockfile. A Reconc failure in use would make it the base.
3. Claude Code's native hooks, permissions, sandbox and managed settings: the runtime every other candidate builds on.
4. [polyfence](https://github.com/lance-lii/polyfence): own shell parser, fail-closed, inline rule tests; no releases yet and no CI mode.
5. [Greenwash CI Integrity](https://github.com/EggsInAJar/greenwash-action): 23 deterministic diff rules for weakened tests and CI; a building block for the test-first decision's property checks, not a replacement (it runs no tests).
6. [tripwires](https://github.com/UDIIA/tripwires), [Flinch](https://github.com/angelnicolasc/flinch), [rulez](https://github.com/bold-minds/rulez_botz): the ideas for the lesson-to-check step.
7. The rest of the verified candidates, below, each for the reason given.

| Candidate | Class | License (file at commit) | Reason |
|---|---|---|---|
| [Reconc](https://github.com/christopher-schulze/reconc) | build on | MIT, `LICENSE` at d404efc (canonical, year and holder filled) | Shell-AST matching, fail-closed, one lockfile for hooks and CI |
| [nomos](https://github.com/safe-agentic-world/nomos) | build on | Apache-2.0, `LICENSE` at 8a88d0f (exact) | Runner-up: best in-session gate; no Stop or CI mode |
| Claude Code hooks, permissions, sandbox ([sandbox-runtime](https://github.com/anthropics/sandbox-runtime)) | adopt | sandbox-runtime Apache-2.0, `LICENSE` at 0bbebed | The runtime; not a boundary on its own |
| [Probity](https://github.com/nizos/probity) | borrow ideas | MIT, `LICENSE` at a263924 | Transcript rules ("this ran since the last write"); raw-string matching, no CI, unpinned `npx` |
| [hookify](https://github.com/anthropics/claude-plugins-official) | reject | Apache-2.0, `plugins/hookify/LICENSE` at 13c93bd | Fails open by design, no tests, wrong shipped Stop example |
| [arai](https://github.com/taniwhaai/arai) | borrow ideas | MIT OR Apache-2.0 at 477ba9f | Telemetry on by default, compiled rules outside the repo |
| [Covenant](https://github.com/visweshdev/Covenant) | borrow ideas | MIT at 25128f3 | Keeps unenforceable clauses visible; its CI checks per-task policy; raw-regex commands |
| [hal-9000 enforce-agent-rules](https://github.com/vinta/hal-9000) | borrow ideas | MIT at 945865c | A procedure only; untested |
| [InstructGuard](https://github.com/reSHARMA/InstructGuard) | reject | MIT at b4e4a4e | Shims fail open; model-written checks run with `exec()` |
| [nono](https://github.com/nolabs-ai/nono) | borrow ideas | Apache-2.0 at 4f88b67 | Confines the file tools too, but leaves `~/.claude` writable |
| [agentsh](https://github.com/canyonroad/agentsh) | borrow ideas | Apache-2.0 at a39371f | Redirect instead of deny |
| [hookwarden](https://github.com/md1qamar/hookwarden) | reject | MIT at 13d023d | Malformed config lets calls through; default allowlist bypass |
| [localmost](https://github.com/federicotdn/localmost) | borrow ideas | GPL-3.0 at 9cfa17b (exact) | ShellCheck AST; global config outside the repo |
| [Veto](https://github.com/PlawIO/veto) | reject | Apache-2.0 at 3d20c7a | Allows all without config; env-var bypass |
| [polyfence](https://github.com/lance-lii/polyfence) | borrow ideas | MIT at 44b081d | Close runner-up; no releases |
| [Cupcake](https://github.com/eqtylab/cupcake) | reject | Apache-2.0 at 27b94b8 | Fails open; optional watchdog sends events to openrouter.ai |
| [IronCurtain](https://github.com/provos/ironcurtain) | borrow ideas | Apache-2.0 at abf2b44 | Governs MCP calls only |
| [trimwrit](https://github.com/DylanMerigaud/trimwrit) | borrow ideas | MIT at a7e0204 | Rules tied to eval cases and pruned; needs model runs |
| [OpenShell](https://github.com/ai-openshell/openshell) | borrow ideas | Apache-2.0 at 7cccb5a | Verified near-fit; strong sandbox, not needed beyond Claude Code's |
| [Sage](https://github.com/gendigitalinc/sage) | borrow ideas | Apache-2.0 at 7f42dc8 | Verified near-fit; outranked on preferences: fails open, raw-regex matching |
| [ipso](https://github.com/ipsofacto-io/ipso) | borrow ideas | Apache-2.0 at da0709b | Decision records carry checks; raw-string Bash |
| [ptuf](https://github.com/watany-dev/ptuf) | borrow ideas | Apache-2.0 at eeba203 | Strong parser; PreToolUse only |
| [bash-policy](https://github.com/liza-mas/bash-policy) | reject | Apache-2.0 at 7260ac8 | Only ever allows for Claude Code |
| [Agent RuleZ](https://github.com/SpillwaveSolutions/agent_rulez) | borrow ideas | `MIT OR Apache-2.0` in `Cargo.toml:21` at 72ed394; no license file in its own tree, so unverified | Raw-regex matching, fails open by default, no CI mode, last commit 2026-03-18 |
| [rulez](https://github.com/bold-minds/rulez_botz) | borrow ideas | MIT at 7184c57 | The enforcement ladder |
| [tastelog](https://github.com/Zu67/tastelog) | reject | MIT at 2276979 | Writes corrections back as prose |
| [Flinch](https://github.com/angelnicolasc/flinch) | borrow ideas | Apache-2.0 at 030e58d (exact) | Proves a check against the real mistake |
| [keeptrue](https://github.com/meryemsakin/keeptrue) | reject | MIT at c1ad31a | Enforces nothing |
| [tripwires](https://github.com/UDIIA/tripwires) | borrow ideas | MIT at 13c08a9 | The only measured keep-or-retire loop |
| [agent-greenflag](https://github.com/raygilbert/agent-greenflag-public) | borrow ideas | Apache-2.0 at fb4a3dd (exact) | Look-back rules over a forgeable history file |
| [Keel](https://github.com/qiweiz94/keel) | borrow ideas | Apache-2.0 at df0b3b3 | Obligations expire after 300 s |
| [SolonGate](https://github.com/solongate/agent-security) | reject | Apache-2.0 at dccceb8 | Malformed policy allows every call |
| [Greenwash CI Integrity](https://github.com/EggsInAJar/greenwash-action) | borrow ideas | MIT at 64871d9 | Building block: diff rules for weakened tests; engine source not read |
| [Sawbuck](https://github.com/sawbuck-ai/sawbuck) | reject | Apache-2.0 at a43fab9 (exact) | Stop hook fails open; tool layer only asks |
| [Marram](https://github.com/raresportan/marram) | borrow ideas | MIT at a4c5303 | Fail-closed Stop and pre-push tiers; forgeable cache |
| [GetMint Engineering](https://github.com/GetMintOrg/Engineering) | borrow ideas | MIT at 4893b17 | Small copy-in hooks; Bash bypasses them |
| [Fairlead](https://github.com/OliverKlug/fairlead) | borrow ideas | Apache-2.0 at 066fe7e (exact) | Strict security gate; denies unknown tools |
| [checkwash](https://github.com/taipei49314/checkwash) | borrow ideas | Apache-2.0 at fa6282b | Weakened-test detection; fails open by default |
| [destructive_command_guard](https://github.com/Dicklesworthstone/destructive_command_guard) | reject | "MIT License (with OpenAI/Anthropic Rider)", `LICENSE` at 30f378d, read whole | The rider grants no rights to Anthropic or anyone acting for it |

All 672 serious candidates, these included, are in [the appendix](2026-12-14-prose-rule-enforcement-appendix.md#software-candidates) with their classes; those never read in source are provisional and unranked, since verification stopped once a base was verified.

### Matrix

Values: native, partial, extensible, unsupported, unverified, one per cell, with a note. H1-H5 are the hard criteria; the P-columns are preferences. A hard-criteria row for every serious candidate is in [the appendix](2026-12-14-prose-rule-enforcement-appendix.md#matrix-of-the-hard-criteria-every-serious-candidate); sources are the records cited in [Limitations checked in source](#limitations-checked-in-source).

| Candidate | H1 license | H2 harness | H3 local | H4 CI model-free | H5 no phase gate | P fail-closed | P shell parsing | P session and CI | P rules in the repo | P other agents | P pinnable release | P maturity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Reconc](https://github.com/christopher-schulze/reconc) | native | native | native (network only for self-update) | native | native (engine and hooks; its TASK grammar is optional and unread at PreToolUse) | native | partial (stdin scripts and one-liners missed: extensible, small, place in its code) | partial (path and file rules gate in CI; command rules hold only in the session, and evidence rules need flags in CI) | native (`.reconc.yml` and a committed lockfile) | native (generators for Codex, Cursor, Copilot and others; read at snippet depth) | native (tagged releases with checksums) | partial (40 tags, one maintainer) |
| [nomos](https://github.com/safe-agentic-world/nomos) | native | native | native | native (no CI mode; its offline decision tests use no model) | native | native | native | partial (offline `nomos test --suite` checks decisions, not the repo; no Stop hook, `internal/agenthook/settings.go:24-53`) | native (a policy bundle can live in the repo) | partial (Claude Code and Codex) | native (release archives, Homebrew, Scoop) | native (64 tags) |
| Claude Code native | native (the agent itself, not a dependency) | native | native | native (not in CI) | native | partial (`onFailure: block` for command, http and mcp_tool hooks; no effect on Stop) | partial (permission rules split compound commands and strip wrappers, then match text; docs only) | unsupported (in-session only) | native (`.claude/settings.json`) | unsupported (Claude Code only) | unverified (the harness's own updates) | native |
| [polyfence](https://github.com/lance-lii/polyfence) | native | native | native | native | native | native | partial (no `cd` tracking) | unsupported | native (`polyfence.yaml`) | native (Codex, Gemini CLI, Antigravity) | unsupported (0 tags) | unsupported (0 tags) |
| [Probity](https://github.com/nizos/probity) | native | native | native | native (no CI mode) | native | partial (no hook timeout set) | unsupported (raw strings) | unsupported | partial (in the repo, but executable code) | native (Codex, Copilot) | partial (npm versions; its hook runs unpinned `npx`) | native (33 tags) |
| [Covenant](https://github.com/visweshdev/Covenant) | native | native | native | native | native | native | unsupported (raw regex) | partial (per-task policy; CI can't see step order) | native | native (Cursor, Gemini adapters) | native (2 releases) | partial (4 tags, alpha) |
| [Marram](https://github.com/raresportan/marram) | native | native | native | native | native | native | unsupported (no tool-call gate) | partial | native | partial (instruction text only for Codex and Cursor) | native (npm, lockfile) | partial (10 tags, created 2026-11) |
| [tripwires](https://github.com/UDIIA/tripwires) | native | native | native | native (no CI mode) | native | partial (fails open by default; a `failClosed` setting) | partial (shell-text helpers) | unsupported | partial (rule files in the repo, state per user in `~/.tripwires`) | partial (Claude Code and Codex) | native (npm 0.1.2) | partial (3 tags) |
| [Greenwash CI Integrity](https://github.com/EggsInAJar/greenwash-action) | native | native (agent-independent) | native | native | native | native (CI job fails on its own errors) | unsupported (diff rules only) | partial (CI only) | unverified (rules built into the bundle) | native (agent-independent) | native (tag or commit) | partial (2 tags) |
| [Agent RuleZ](https://github.com/SpillwaveSolutions/agent_rulez) | unverified (manifest only) | native | native | native (no CI mode) | native | unsupported (fails open by default) | unsupported (raw regex) | unsupported | partial (project or `~/.claude/hooks.yaml`) | native (Copilot, Gemini CLI, OpenCode; snippet depth) | partial (13 tags; `cargo install --git`, no lockfile) | partial (13 tags, last commit 2026-03) |
| [Sage](https://github.com/gendigitalinc/sage) | native | native | extensible (cloud checks are settings, small; a version check still sends an installation ID and config flags) | native | native | unsupported | unsupported | unsupported | unsupported (its own threat files and `~/.sage` exceptions) | unverified | native (16 tags, npm) | native |
| [OpenShell](https://github.com/ai-openshell/openshell) | native | native (wraps the agent) | extensible (telemetry is an environment setting, small) | native | native | native | unverified | unsupported | unverified | native (wraps any agent) | partial (pre-release tags only) | native |

The other verified candidates' values follow their reasons in the table above; each is in the appendix with its records.

**Blends considered.** nomos in the session needs a wrapper for its path rules at Stop and in CI, one action per call and with its exit status unread; Reconc checks them natively from one lockfile. Neither runs command rules in CI. Claude Code's prompt and agent hooks cover the model-judged rows of the inventory (8, 20, 24, 30, 34-37, 62, 84 and 88) without a tool, failing open. Greenwash's rules could seed the test-first decision's property checks, but that design belongs to the test-first work.

**Scenario walk.**
- *Block a forbidden tool call:* a Reconc `forbid_command` rule on `git push` or `git commit` is matched through the shell AST, so `bash -c 'git push'` and `cd x && git push` are caught; `git -C dir push` is caught as a push, though not by directory. A heredoc or redirect that writes a file is a literal Bash write target, judged by the same path rules as the edit tool, so a ban on Bash writes alone falls to the custom native hook; a write made by `python -c` is missed until the upstream addition. A stopgap forbid on interpreter one-liners would also block the prior-art-search skill's own settings read (`skills/prior-art-search/SKILL.md:196`), so it isn't recommended.
- *Check the result at commit and in CI:* `reconc ci` runs the path and file rules on the staged tree or the diff, and the repo's checks run beside it (where they run waits on [Q1](#open-design-questions)). Rules about files in the gitignored `tmp/` (the inventory's advisory Stop rows) have no trace CI can read: in a session without repo hooks they run only from the `mise` task at hand-back.
- *Stop repeated pitfalls:* a recurring mistake becomes a Reconc rule, a test or a lint rule through the lesson-to-check step, proved to fail on the mistake first; tripwires' measured verdicts are the model for retiring it.
- *A new requirement:* a rule added to `.reconc.yml` (or a pack), then `reconc refresh .` and the lockfile diff in review; how rules shipped with the delivery-loop skill reach a consumer's lockfile waits on [Q2](#open-design-questions).
- *An agent edits its own hooks:* Reconc's ConfigChange guard refuses settings changes that disable it, and CI catches what a local bypass let through; what keeps the hook files themselves out of reach is [Q3](#open-design-questions).
- *A fresh CI clone, an upgrade and a cloud container:* Reconc is a single Go binary with tagged releases, checksums and SBOMs, pinnable through mise's GitHub backend, and Renovate can bump the tag. With the binary not yet installed, its wrapper denies every PreToolUse call and doesn't install it, so installation has to come first ([Q2](#open-design-questions)).

## Near-fits and gaps

### Near-fit classes

| Class (the hard criteria its members fail) | Member | Verified | After the reading |
|---|---|---|---|
| Hosted by default (H3), a setting turns it off | [Sage](https://github.com/gendigitalinc/sage) | yes | verified near-fit (its URL, file, package and skill checks are settings; the version check that remains sends no session content); outranked on preferences: fails open, raw-regex matching |
| Hosted by default (H3), a setting turns it off | [OpenShell](https://github.com/ai-openshell/openshell) | yes | verified near-fit (telemetry off by environment setting or build); not needed beyond Claude Code's sandbox |

### Gaps and routes

| Candidate | Gap | Class of gap | Addition point or evidence | Size | Routes open (size by each) | Recommended |
|---|---|---|---|---|---|---|
| [Reconc](https://github.com/christopher-schulze/reconc) | Warn-mode rules tell the agent nothing, and there is no "ask" decision | additive | its CLI (`reconc done .` lists open warnings), called from a native command hook that returns `additionalContext`: public extension point; evidence `internal/runtime/agentsession/handlers.go:90-93,1088-1100`, `stop_handler.go:247-251`, `stop_release.go:140-153` at d404efc | small | wrap (small) | wrap |
| [Reconc](https://github.com/christopher-schulze/reconc) | A shell script fed on stdin isn't analysed, and the analysis still reports complete | additive | `internal/shellcommand/shellcommand.go:692-708` (nestedCommandString) and `:1238-1254` (shellCommandArgument) at d404efc; place in its code | small | contribute upstream (small), fork (small) | contribute upstream, as a pull request, with a fork until it is merged |
| [Reconc](https://github.com/christopher-schulze/reconc) | Interpreter one-liners (`python -c`, `perl -e`) are opaque | additive | `internal/shellcommand/shellcommand.go:1488-1495` (isShell) at d404efc; place in its code | small | contribute upstream (small), fork (small) | the same pull request |
| [Reconc](https://github.com/christopher-schulze/reconc) | The built-in shell guard can't be turned off or narrowed | additive | `internal/runtime/agentsession/handlers.go:267-274` (unconditional call) and `shell_guard.go:34-107,370-385` at d404efc; place in its code | small | contribute upstream (small), fork (small) | contribute upstream, as an issue through its feature form first (a behaviour change), then a pull request |
| [Reconc](https://github.com/christopher-schulze/reconc) | Rules scoped to one tool, and rules on `Agent`, `SendMessage` and `WebFetch` | additive | `internal/policy/types.go:218-309`, `internal/runtime/events.go:53-72`, `internal/hooks/generators.go:99-105`, `handlers.go:383-385` at d404efc; place in its code | large | contribute upstream (large), fork (large) | contribute upstream, as an issue through its feature form first (a large behaviour change, `CONTRIBUTING.md:13-14`), with a fork until it is merged; the verdict doesn't take this route: custom piece (a) carries these rows (Gap comparison) |
| [Reconc](https://github.com/christopher-schulze/reconc) | Conditional rules beyond its composites (which fire only on writes) | additive | its `require_script` rule kind, `internal/runtime/evaluator_rules.go:274-283` at d404efc: public extension point | small | extend (small) | extend (small), but no row of custom piece (a) qualifies: rows 3 and 50 fire on a write but need the writing session's identity and the tool name, which `ScriptInput` lacks (`internal/runtime/script.go:77-86` at d404efc); the verdict leaves this addition untaken |
| [nomos](https://github.com/safe-agentic-world/nomos) | No Stop or CI mode | additive | its CLI, `nomos policy test --action` (`cmd/nomos/main.go:902-938` at 8a88d0f): public extension point; native Stop would attach in `internal/agenthook/settings.go:27-53` and `hook.go:188-190` | small by a wrapper; large natively | wrap (small); contribute upstream (large), fork (large) for native Stop | wrap, should nomos become the base |
| [Sage](https://github.com/gendigitalinc/sage) | Cloud checks on by default (H3) | additive | its config, `packages/core/src/types.ts:339-477` at 7f42dc8: a setting | small | extend (small) | extend |
| [OpenShell](https://github.com/ai-openshell/openshell) | Telemetry on by default (H3) | additive | `OPENSHELL_TELEMETRY_ENABLED`, `crates/openshell-core/src/telemetry.rs:296-355` at 7cccb5a: a setting | small | extend (small) | extend |

### Upstream receptiveness

[Reconc](https://github.com/christopher-schulze/reconc), read 2026-12-23 (output saved in the run's scratch files):

| Field | Value | Read on |
|---|---|---|
| Outside merges | Of 6 closed pull requests: 3 merged; 0 of the merged from outside, median n/a; 0 from outside closed unmerged | 2026-12-23 |
| Outside requests | Of 0 closed issues: 0 from outside; 0 closed as completed | 2026-12-23 |
| Open backlog | 0 open pull requests; median age n/a | 2026-12-23 |
| The gap's issue | None found, open or closed, issues or pull requests: `repo:Christopher-Schulze/reconc heredoc stdin shell`, `… python -c interpreter`, `… shell guard`, `… dynamic command`, and second wordings `… stdin`, `… heredoc`, `… python -c`, `… interpreter one-liner`, `… perl -e`; for the tool-scope gap, `… tool matcher`, `… per-tool rule`, `… WebFetch`, `… tool scope`, `… SendMessage` | 2026-12-23 |
| Contribution policy | Archived: no. Pull requests: accepted (`pull_request_creation_policy: all`). Issues: accepted through bug and feature forms; blank issues off (`.github/ISSUE_TEMPLATE/config.yml:1`). `CONTRIBUTING.md:13-14` at d404efc: keep pull requests to one logical change; large changes agree scope in an issue first. The feature form asks for the problem, the smallest contract, evidence and boundaries (`.github/ISSUE_TEMPLATE/feature.yml:11-59`). `CONTRIBUTING.md`, the templates and the README say nothing about AI-assisted contributions or who writes the text | 2026-12-23 |

Answers to the record's seven questions (archived; pull requests accepted; issues accepted; pull requests turned outside work away; pull requests going unmerged; issues turned outside work away; this gap refused): no, yes, yes, no, no, no, no. Upstream is not unreceptive: no one from outside has tried a channel yet. Recommendation: contribute upstream as a pull request, with a fork carrying the change until it is merged, and pass on the condition that a substantial behaviour change agrees scope in a feature-form issue first.

### Gap comparison

The custom pieces together are medium (about fifteen small native hook scripts that can share one dispatcher, and a procedure in an existing skill; Verdict item 3's result checks are left out, since every base needs them alike), so the comparison covers each finalist. It classifies the gaps that were read for: Reconc's, nomos's, Sage's and OpenShell's. For the other finalists no addition point was read, so their gaps are not classified, and the reason against each is that the ranking and this comparison favour Reconc, which meets every hard criterion and the need's session-and-CI requirement as it stands; the gap and the preferences named beside each say where it falls behind.

| Finalist | Gaps, classified where read | What the custom pieces would duplicate of it | Why it isn't the better base |
|---|---|---|---|
| [Reconc](https://github.com/christopher-schulze/reconc) (the base) | Rules scoped to one tool, and rules on `Agent`, `SendMessage` and `WebFetch`: additive, large. Conditional rules beyond its composites: additive, small (both in Gaps and routes) | its PreToolUse dispatch, for the rows custom piece (a) carries | It is the base. Custom piece (a) is built apart from it because the tool-scope additions are large, and the small `require_script` addition fires only when a written path matches and gets no tool name or session, so it carries none of piece (a)'s rows; Claude Code's own hooks are a public extension point that already sees every tool |
| [nomos](https://github.com/safe-agentic-world/nomos) | No Stop or CI mode: additive, small by a wrapper, large natively (Gaps and routes) | its `ask` decision, for the advisory rows | With the wrapper it checks changed paths one action per call and still runs no command rule in CI, which is what Reconc's path rules already do natively from one lockfile; whether the wrapper can rely on its exit status is unread. The ranking and the comparison favour Reconc |
| [Sage](https://github.com/gendigitalinc/sage) | Cloud checks on by default (H3): additive, small, a setting (Gaps and routes). No CI mode: not classified | its PreToolUse threat checks | Fails open and matches raw regexes, and its rules are its own threat files rather than the repo's; the ranking favours Reconc |
| [OpenShell](https://github.com/ai-openshell/openshell) | Telemetry on by default (H3): additive, small, a setting (Gaps and routes). No rule check at Stop or in CI: not classified | its sandbox policy | A sandbox, not a rule checker: it confines as Claude Code's own sandbox already does, and checks none of the inventory's Hook or Result rows; the ranking favours Reconc |
| [polyfence](https://github.com/lance-lii/polyfence) | No Stop or CI mode: not classified | its native hooks | No releases to pin; the ranking favours Reconc |
| [Probity](https://github.com/nizos/probity) | No CI mode: not classified | transcript rules | Raw-string matching, which the heredoc and git rules defeat; Reconc's `require_command_success` covers "checks ran before hand-back" |
| [Covenant](https://github.com/visweshdev/Covenant) | Its CI checks per-task policy, not the repo's rules: not classified | one rule file for hooks and CI | Raw-regex command matching; the ranking favours Reconc |
| [Marram](https://github.com/raresportan/marram) | No per-call gate: not classified | Stop and pre-push gate tiers | Rule helpers for JavaScript and TypeScript only, a verdict cache the agent can forge |
| [tripwires](https://github.com/UDIIA/tripwires) | No CI mode: not classified | per-rule verdicts and the retire-after-a-month method | Fails open by default, rules are hand-written JavaScript, its state lives per user outside the repo; the lesson step borrows its method |
| [Flinch](https://github.com/angelnicolasc/flinch) | AGENTS.md's process rules out of reach (it notices only corrections to code a turn rewrote): not classified | proving a check fails on the mistake | Can't retire a check; the lesson step borrows its method |
| [Agent RuleZ](https://github.com/SpillwaveSolutions/agent_rulez) | License unverified (H1, manifest only); no CI mode: not classified | YAML rules in Claude Code hooks | Fails open by default, raw regex |
| [Keel](https://github.com/qiweiz94/keel) | No CI mode: not classified | content rules and test-before-commit obligations | Obligations expire after 300 s, state unprotected, Stop hook observes only |
| [agent-greenflag](https://github.com/raygilbert/agent-greenflag-public) | No CI mode: not classified | look-back rules | Its history file is unsigned and writable by the agent; whole-string glob matching |
| [hookify](https://github.com/anthropics/claude-plugins-official) | No CI mode: not classified | rules in Claude Code hooks | Fails open by design, no tests, a wrong shipped Stop example |
| [hookwarden](https://github.com/md1qamar/hookwarden) | No CI mode: not classified | PreToolUse rules | A malformed config lets calls through; a default allowlist bypass |
| [Veto](https://github.com/PlawIO/veto) | No CI mode: not classified | PreToolUse rules | Allows everything without config; an environment-variable bypass |
| [Cupcake](https://github.com/eqtylab/cupcake) | No CI mode: not classified | a policy engine behind the hooks | Fails open; its optional watchdog sends events to openrouter.ai; the ranking favours Reconc |
| [Sawbuck](https://github.com/sawbuck-ai/sawbuck) | No CI mode: not classified | a Stop gate | Its Stop hook fails open and its tool layer only asks |
| [SolonGate](https://github.com/solongate/agent-security) | No CI mode: not classified | PreToolUse policy | A malformed policy allows every call |

The other finalists, ptuf, localmost, ipso, Fairlead, checkwash, GetMint, rulez, trimwrit, arai, nono, agentsh, IronCurtain and hal-9000, have their gaps not classified for the same reason; what each lacks is in its reason in the candidates table, and each is **borrow ideas** for the idea named there. Excluded on grounds that aren't gaps: bash-policy and keeptrue (one only ever allows, the other enforces nothing, so neither is a candidate for the need), InstructGuard and tastelog (their mechanism contradicts the need), and destructive_command_guard (license).

## Limitations checked in source

Verified:
- Reconc's command matcher walks a `mvdan.cc/sh/v3` AST through chains, substitutions, six shells' `-c` bodies, `eval`, `find -exec`, `xargs` and about 20 wrappers: *verified in source* (`internal/shellcommand/shellcommand.go:1-1525` at d404efc).
- Reconc misses scripts fed to a shell on stdin and interpreter one-liners: *verified in source* (`shellcommand.go:692-708, 1238-1254, 1488-1495` at d404efc).
- Reconc has no working-directory model: `git -C dir` is skipped as a global option and `cd` gets only a text normalisation: *verified in source* (`shellcommand.go:215-272`; `internal/runtime/evaluator_normalize.go:198-418` at d404efc).
- Reconc's built-in shell guard runs on every command tool call, even while hooks are paused, and blocks commands its parser can't fully analyse, `git clean` without a dry run, `git reset --hard` and unknown git subcommands: *verified in source* (`internal/runtime/agentsession/handlers.go:267-274`, `operator_administration.go:217-231`, `shell_guard.go:34-107, 370-385` at d404efc).
- Reconc's warn mode gives the agent nothing at PreToolUse, and at Stop only a once-a-session notice to the person; it never emits "ask": *verified in source* (`handlers.go:90-93, 1088-1100, 1139-1154`; `stop_handler.go:247-251`; `stop_release.go:140-153` at d404efc).
- A blocking Reconc Stop releases when the same block repeats or after 3 holds per user turn, and a Claude Stop hook lets the stop through after a 30-second timeout: *verified in source* (`stop_release.go:11-13, 57-76`; `internal/hooks/platforms.go:213` at d404efc).
- Reconc fails closed on every PreToolUse error path and sets `onFailure: block` on generated gating hooks; with the binary missing its wrapper denies every PreToolUse call and doesn't install: *verified in source* (`handlers.go:224-469`; `internal/hooks/generators.go:76-95`; `internal/hooks/wrapper.go:19-199`, `wrapper_unavailable.go:30-114` at d404efc).
- Reconc's rules have no field that scopes a rule to one tool, so Bash write targets fall under the same path rules as the edit tool: *verified in source* (`internal/policy/types.go:218-309`; `shellcommand/write_targets.go:59-225` at d404efc).
- Reconc's TASK grammar is optional and unread at PreToolUse; `reconc done` checks evidence and task completeness, not the order of phases: *verified in source* (`handlers.go:260-469`; `completiongate/gate.go:405-454` at d404efc).
- Reconc compiles rules deterministically, with no model, and its CI mode evaluates the same lockfile on git-derived write paths; command rules need recorded evidence: *verified in source* (`internal/extractor/extractor.go:1-359`; `internal/cli/ci_cmd.go:15-84`, `ci_preparation.go:18-105` at d404efc).
- In a fresh CI clone, `reconc ci` gates on path and file rules, fails evidence rules unless the evidence is passed as flags, and passes `forbid_command`, which gets no commands; `forbid_command` matches the program by basename and later words literally, with `command_match: prefix` at word boundaries and no glob or regex: *verified in source* (`internal/runtime/evaluator_rules.go:231-952`, `internal/runtime/evaluator_match.go:76-115`, `internal/cli/ci_options_cmd.go:42-102` at d404efc).
- Reconc's hooks don't see `Agent`, `SendMessage` or `WebFetch`, and its rules carry no tool field: *verified in source* (`internal/hooks/generators.go:99-105,127-140`, `handlers.go:383-385`, `internal/policy/types.go:218-309` at d404efc).
- Reconc says it is not a sandbox: a process running as the same user can replace its policy, hooks or binaries: *verified in source* (`README.md:1236-1259` at d404efc).
- nomos fails closed with a watchdog and matches a lexed command: *verified in source* (`cmd/nomos/hook_watchdog.go:12-54`; `internal/agenthook/shell.go:12-567` at 8a88d0f); it registers no Stop hook, and a Stop payload makes its hook exit 2 (`internal/agenthook/settings.go:27-53`, `hook.go:188-190`); its CLI evaluates one action per call (`cmd/nomos/main.go:902-938`).
- Probity's rules match raw strings, and writes through Bash never count as writes: *verified in source* (at a263924; records in the appendix).
- hookify always exits 0 and has no tests: *verified in source* (`plugins/hookify` at 13c93bd).
- Agent RuleZ matches raw regexes, fails open by default, and has no license file in its own tree: *verified in source* (`hooks.rs:841-889`, `config.rs:64-66`, `Cargo.toml:21` at 72ed394).
- Claude Code: PreToolUse deny, `updatedInput` and exit 2; `onFailure: block` for command and http hooks from v2.1.295 and mcp_tool hooks from v2.1.328, with no effect on Stop; prompt and agent hooks per event; Stop hooks capped at 8 continuations; settings reload live; `allowManagedHooksOnly` blocks user, project, local and plugin hooks: *docs only* ([hooks](https://code.claude.com/docs/en/hooks.md), [permissions](https://code.claude.com/docs/en/permissions.md), [settings](https://code.claude.com/docs/en/settings.md), read verbatim 2026-12-14).
- Claude Code's Bash sandbox covers Bash, PowerShell and Monitor but not the file tools, hooks or local MCP servers, and Claude can rerun a command outside it unless that retry is off: *docs only* ([sandboxing](https://code.claude.com/docs/en/sandboxing.md)). sandbox-runtime's built-in write-deny list doesn't name `.claude/settings.json`: *verified in source* (`sandbox-utils.ts:21-49` at 0bbebed); whether Claude Code adds its own deny for it: not verified.
- Licenses of the candidates in the table above: each `LICENSE` file compared with GitHub's canonical text word by word (records in the appendix), except Agent RuleZ, which has no license file in its own tree (unverified), and destructive_command_guard, whose rider has no canonical text and was read whole.

Could not verify:
- Reconc's per-rule evaluators (`CheckRepoPolicy`) beyond the paths cited; its "makes no network calls" claim beyond the `net/http` import listing; where its operator pause is stored, though `reconc ci` passes while one is active (`internal/cli/ci_cmd.go:34-37`).
- Reconc's receipt fallback for `require_command` and its challenge lookup for `require_command_success`; whether `nomos policy test` exits non-zero on a deny (a wrapper parses its JSON decision until that is read).
- Greenwash's engine source, which lives in a separate repository.
- libraries.io: unavailable (setting not set).
- Six repositories listed as live that returned 404 on 2026-12-22 and 2026-12-23 (h-brooks/verify-gate, normanleeUI/hook_tests, santhoshkumarhari/test-count-ratchet, santhoshkumarhari/agent-tamper-guard, mrmi63830/falsegreen, vanmarkic/lagendwa; their npm tarballs were read), and Bipin583/agent-firewall, conneroisu/conclaude and Trustie-Labs/factory (404 on 2026-12-21 and 2026-12-22).
- Five arXiv queries of round 10, including every newest-first query, which failed on a rate limit in the last round.

## Papers

The papers the findings cite. Every paper recorded is in [the appendix](2026-12-14-prose-rule-enforcement-appendix.md#papers) with its read state and class. License: n/a.

| Paper | Read state | Evidence strength | Review status | Class | Claim (tag) |
|---|---|---|---|---|---|
| [Beyond Prompts: Runtime Contracts for Coding Agents](https://arxiv.org/abs/2611.19549) | read in full | experiment | preprint | borrow ideas | Enforced contracts left no oracle-detected violation in 104 paired runs, against 21-55% with no rules; against prompted rules the 17-point reduction was not significant (paper-reported) |
| [I Told You Not To](https://arxiv.org/html/2612.09551) | read in full | experiment | preprint | borrow ideas | A rule far back in context was broken in 33% of runs, restated before the task in under 2% (paper-reported) |
| [Markdown Is Not a Firewall](https://arxiv.org/html/2611.27112) | read in full | weak experiment | preprint | borrow ideas | A rules file acted as advice and cost one agent a third of its hidden-test score; a design error left the file's boundary effect unmeasured (paper-reported) |
| [Where should a rule live?](https://zenodo.org/records/24248575) | read in full | experiment | unreviewed report | borrow ideas | For a standing rule before an action, the moment of delivery mattered, not the place (paper-reported) |
| [ContextCov](https://arxiv.org/abs/2603.00822) | read in part (abstract, sections 1-2, 3 intro, 4.1-4.5, 5, 7, 8) | experiment | preprint | borrow ideas | Compiling AGENTS.md into checks raised compliance to 88% from 67% prompt-only (paper-reported) |
| [Rules to Tools](https://arxiv.org/abs/2610.00313) | read in part (abstract, sections 1-6, appendices A-I) | experiment | preprint | borrow ideas | Adding an executable check to a rule gave a task-dependent gain whose interval spans zero (paper-reported) |
| [AgentPolicyForge](https://arxiv.org/html/2610.28989) | read in full | experiment | preprint | borrow ideas | With the policy in its prompt an agent still ran violating calls in 13-15% of threat episodes; a separate guard got about 8%; every violating case used an allowed tool by design (paper-reported) |
| [When the Gate Fails](https://arxiv.org/abs/2612.16477) | read in part (abstract, 1, end of 6.1, 6.2, 7.4, 8, 9) | experiment | preprint | borrow ideas | Pre-tool gates that fail open were bypassed (paper-reported) |
| [Who Guards the Guard?](https://arxiv.org/abs/2612.22175) | read in part (abstract, 1, 4.1, 5.2, appendix D) | experiment | preprint | borrow ideas | The same author measures execution integrity of agent security controls (paper-reported) |
| [Green CI, Swallowed Errors](https://arxiv.org/abs/2612.02421) | abstract only | experiment | preprint | borrow ideas | The abstract reports plain CI accepted 85.8% of wrong repairs (paper-reported) |
| [Fixed or Deleted?](https://arxiv.org/abs/2611.29162) | abstract only | experiment | preprint | borrow ideas | The abstract reports a deleted-file check cut "repairs" by deletion from 65 to 9 of 375 runs (paper-reported) |
| [Truthgate](https://arxiv.org/abs/2611.23335) | abstract only | experiment | preprint | borrow ideas | The abstract reports deterministic rules over a host-kept record caught 27 of 55 natural cheats, an LLM judge all 55 (paper-reported) |
| [The Verification-Stopping Asymmetry](https://arxiv.org/abs/2612.31933) | read in part (main text of sections 1-10) | observational study | preprint | borrow ideas | An unsound hard gate led agents to rewrite 4 of 4 tests to evade it (paper-reported) |
| [Evaluating Process Rules for AI Coding Agents](https://arxiv.org/abs/2612.27948) | read in full | weak experiment | preprint | borrow ideas | Post-incident rules fixed their own incident, not a held-out one, for one examinee; the registered primary verdict is "not established" (paper-reported) |
| [Auditing Coding-Agent Rule Updates under Selective Feedback](https://zenodo.org/records/23234126) | read in full | weak experiment | preprint | borrow ideas | A rule certified on history missed every future variant of its command family (paper-reported) |
| [Persistence Is Not Governance](https://zenodo.org/records/25281459) | read in part (abstract, summary, 1-4, 5.1-5.6, 6.1, 6.2.4-6.2.9, 6.3, 7-11; not 6.2.1-6.2.3 or appendices A-F) | observational study | unreviewed report | borrow ideas | From seven cases, the authors hypothesise that corrections hold only where the next run reads them (paper-reported) |
| [The Lessons Loop](https://zenodo.org/records/24724208) | read in full | observational study | preprint | borrow ideas | A ladder of homes for a lesson (check, test, skill, instructions, reference), each change verified (paper-reported) |
| [Phantom Guardrails](https://arxiv.org/abs/2607.13083) | abstract only | experiment | preprint | borrow ideas | The abstract reports a harness optimiser invented a violation and enabled a guard in 15 of 60 runs (paper-reported) |
| [Do Agents Need Optimized Skills?](https://arxiv.org/html/2612.08318) | read in part (3, 4, opening of 5, 6, 7, appendix G) | experiment | preprint | borrow ideas | A pass-rate gate kept none of the edits that removed an ignored wrong instruction (paper-reported) |
| [When Skill Libraries Help Coding Agents](https://arxiv.org/html/2612.26833) | read in part (II, III, V, VII-IX) | experiment | preprint | borrow ideas | Skills raised adherence without significant gains; widening verification gave +11.3 points (paper-reported) |

Semantic Scholar supplied some of the recommendation data behind these papers.

## Worth retrieving manually

None: every abstract-only paper that bears on the verdict is open access. The publisher-hosted ones are open by OpenAlex: [When No Enforceable Locus Exists](https://dl.acm.org/doi/pdf/10.1145/3858063.3858819), [Toward Instructions-as-Code](https://doi.org/10.1145/3793302.3793601), [The Stability Trap](https://doi.org/10.1145/3805689.3806536) and [Context Inheritance](https://dl.acm.org/doi/pdf/10.1145/3843282.3844425) as hybrid, [Stop Means Stop](https://doi.org/10.1109/access.2026.3740448) as gold. They were judged not decisive from their abstracts (appendix): each bears on why prose rules slip or on judge reliability, which the papers read in full already settle for this verdict.

## Coverage ledger

| Route | State | Queries or reason |
|---|---|---|
| The stack itself | searched | Claude Code's hooks, permissions, settings and sandboxing docs read verbatim; the repo's prek, mise and CI config |
| Earlier notes and decisions | searched | `docs/prior-art/2026-11-09-agentic-development-process.md`, the synthesis note, `docs/decisions/` |
| GitHub repository search | searched | 31 wordings over 10 rounds, both sorts in round 1 |
| GitHub topics | searched | 35 lookups and topic searches |
| GitHub topics for agent skills | searched | `topic:agent-skills`, `topic:claude-skills` and `topic:mcp-server` with the need's terms, in round 1 |
| GitHub code search | searched | 13 queries in rounds 1-9; not run in round 10, where it found almost nothing beyond the seeds' own organisations |
| GitLab search | searched | 4 |
| Codeberg search | excluded | blocks scripted clients; searched instead through `site:codeberg.org` web queries |
| npm | searched | 32 |
| PyPI | searched | 22, through `site:pypi.org` web queries (its search page blocks scripted clients) and the JSON API for known names |
| crates.io | searched | 20 |
| libraries.io | unavailable | setting not set |
| Homebrew formulae, AUR, ecosyste.ms | searched | 2, 3 and 5 |
| nixpkgs | excluded | condition unmet: no brotli decompressor |
| lib.rs | excluded | blocks scripted clients; crates.io covers it |
| LibHunt | searched | 12 |
| Awesome lists | searched | 6, plus lists read entry by entry |
| Awesome lists for agent skills | searched | the awesome-claude-code and awesome-claude-hooks lists read entry by entry (rounds 1, 2, 7) |
| alternativeto.net | excluded | blocks scripted clients; searched instead through "alternatives to" web queries |
| General web search | searched | 138 |
| Cross-language equivalents | searched | 10 |
| Hosted services | searched | 11 (vendor docs, Gemini CLI, Codex and Cursor hooks) |
| Skill directories, Claude Code plugin marketplaces, MCP Registry | searched | 4, 2 and 4 |
| PulseMCP | excluded | its robots.txt names ClaudeBot as disallowed; the MCP Registry covers MCP servers |
| Anthropic's skills repo | excluded | reference skills hold no enforcement hooks; the plugin marketplace covers Anthropic's hook plugins |
| aitoolnet.com | searched | sitemap grep and tool pages |
| arXiv | searched | 144, plus 56 full-text reads; 5 round-10 queries failed on a rate limit |
| OpenAlex | searched | 275 (searches, references, citations, related, `get`) |
| Semantic Scholar | searched | 45 recommendations and lookups |
| OpenAIRE | searched | 21 |
| Hugging Face papers | searched | 31 |
| papers.cool | searched | 3 |
| Zenodo | searched | 21 record and file reads (its search API is disallowed by robots.txt) |
| Crossref | excluded | the question is about LLM agents, not a classic software-engineering topic; OpenAlex covers it |
| Europe PMC | excluded | not a science-domain or biomedical need |

Each route's queries, round by round, are in [the appendix](2026-12-14-prose-rule-enforcement-appendix.md#coverage-ledger-by-route).

## Snowball rounds

Ten rounds ran; the counts of software candidates with a need record (re-read known candidates included) were 83, 55, 38, 57, 47, 59, 89, 71, 103 and 70, and of papers recorded 60, 66, 23, 57, 52, 62, 59, 46, 37 and 18. **The search stopped at the cap of 10 rounds while rounds were still adding serious candidates.** The open leads are the 188 relevant repositories round 10 recorded as seen but didn't read, 28 hits its keyword filter missed, the clusters of near-identical test-cheat detectors (36 added in round 10) and "done"-claim gates (12 added), and the abstract-only papers in the appendix. Their descriptions resemble the classes already verified; none of them was read.

## Open design questions

| Question | Candidate or custom piece, and the cost it bears on | Options seen | What would settle it | Design work that will decide it |
|---|---|---|---|---|
| Q1. Where the repo's own checks run, and how each Stop rule also runs at hand-back | the repo-specific checks, and the advisory Stop rules: whether they attach to Reconc | Reconc `require_script` rules; pytest as today; prek hooks; a `mise` task that runs the Stop rules | where AD-215 puts the gates, with the process-component decision's rule that a hook's check also runs where repo hooks are forbidden | AD-215 |
| Q2. How Reconc reaches consumer repos, is pinned and is bootstrapped | [Reconc](https://github.com/christopher-schulze/reconc): delivery cost, and the fresh-clone case where its wrapper denies every call until the binary is installed | plugin; copier template; APM; mise's GitHub backend; install at SessionStart before the first gated call; how rules shipped with the delivery-loop skill reach a consumer's lockfile | the hook-delivery design | AD-215, with AD-152's ruling |
| Q3. How the agent is kept from turning its own hooks off, or editing the state they read | the native runtime: whether `allowManagedHooksOnly` is used; [Reconc](https://github.com/christopher-schulze/reconc): whether its session-state root (`~/.reconc/sessions/claude/`, or where `RECONC_CLAUDE_STATE_DIR` or `RECONC_HOME` puts it) is a protected path | adopt it, with every hook declared in managed settings or a managed force-enabled plugin; don't, and rely on permission denies on settings, hook and state paths, managed precedence and Reconc's ConfigChange guard | the settings-tiers decision's fixtures, which record each key's tier behaviour | AD-215 |
| Q4. Where the lesson-to-check step lives | the lesson-to-check custom piece: its size | a routing rule in session-wrap-up (AD-114's ladder); part of the delivery-loop skill; its own skill | which component owns lessons | AD-114, with AD-228 for counting recurrence |

## Refresh trigger

When AD-215 designs the gates-and-hooks leaf, or by 2027-06-14, whichever comes first: Reconc is seven months old and the field adds dozens of tools a month.
