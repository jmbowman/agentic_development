# Prior art: installing pinned skills, their rules and their hooks into template-made repos (2027-01-01)

- **Supersedes:** in [the shared-guidance note](2026-12-06-shared-guidance-delivery.md), only what it says of dotagents, rulesync and AgentsMesh, and only for installing whole skills with their hooks. That note still stands on delivering rule files.
- **Effort:** full method, because every template and every consumer repo adopts the choice.
- **Already known:** the developer knew of no tool beyond the six leads in task AD-585 and had dismissed none. The HLD installs the skills package with APM, held below 0.37 ([repo-setup design](../intent/repo-setup/repo-setup-design.md)). AD-584 already rules that a skill's hooks ship inside the skill's folder, as a Claude Code skills-folder plugin; commit gates stay with AD-215.

## Need and criteria

A package of Claude Code skills lives in one git repository. Some skill folders also hold always-loaded rule files and hooks. Repos rendered from a copier template need those skills installed reproducibly, with updates arriving as Renovate pull requests, in local sessions, worktrees, CI and cloud sessions.

| Requirement as stated | Goal or means | Underlying need |
|---|---|---|
| Pinned skills, rules and hooks | goal | every clone runs the same reviewed version |
| Updates by Renovate | goal | a release reaches consumers as a pull request, with no hand edits |
| Works in worktrees, CI and cloud sessions | goal | one committed lock gives the same result everywhere |
| A manifest in `.config/<template>/`, skills installed and not committed, links from `.claude/` | means | the template's files stay apart from the repo's own. A tool that needs another layout stays in, with the cost stated |

**Common uses** (the developer's):
1. A freshly rendered repo gets the pinned skills, rules and hooks with one setup command.
2. A skills release reaches every consumer through Renovate pull requests, with no hand edits.
3. A new worktree, a CI run or a cloud session of a consumer gets the same versions from the lock file.

**Hard criteria:**
- **H1, license:** permissive.
- **H2, pins:** exact pins with a lock file that decides what is installed.
- **H3, whole folder:** a skill's folder arrives whole, so the rules and hooks inside it arrive too.
- **H4, own files:** the repo's own files are left alone.
- **H5, worktrees and CI:** installs from the lock in both.

**Preferences:**
- **P1:** Renovate updates it.
- **P2:** brings a package's own dependencies (here LID's skills).
- **P3:** works with a manifest in a subdirectory.
- **P4:** registers hooks in the agent's settings itself.
- **P5:** cloud sessions; **P6:** agents other than Claude Code.
- **P7:** maintenance, ownership and maturity; **P8:** no runtime beyond Python and single binaries.

## Verdict

**Adopt [APM](https://github.com/microsoft/apm): keep it, and move past 0.36 by installing to its `agent-skills` target instead of `claude`.**

- **It meets every hard criterion and has the best fit on the preferences.** Renovate has a manager for it, it brings LID's skills through this package's own manifest, and its manifest works in a subdirectory.
- **The `agent-skills` target removes the reason for the 0.37 cap.** From 0.37, APM installs a Claude Code plugin such as LID whole, as a native plugin, for the `claude` target. The only per-dependency way to prevent that is the object form of an `apm.yml` entry, which Renovate doesn't read. But a manifest with `targets: [agent-skills]` installs every skill loose into `.agents/skills/`, from the plain string pins that Renovate does read. Run with APM 0.35.1, 0.36.1 and 1.0.2 on a copy of this package that lists the target, it gave all seven skills each time. v0.4.0 lists only `claude`, so an `agent-skills` install skips it.
- **Hooks arrive by the route AD-584 chose.** A nested `.claude-plugin/plugin.json` and `hooks/hooks.json` in a skill's folder survive the install. Claude Code 2.1.358 lists the folder, reached through the template's link, as an enabled plugin with its five hook events. No live session was run, and Anthropic-hosted cloud sessions probably don't load such a plugin, a gap AD-584 accepts if its tests confirm it.

No tool read does better on hooks for this setup. Several register a package's hooks in settings themselves ([palm](https://github.com/PalionTech/palm), [kendex](https://github.com/vanillagreencom/kendex), [nodus](https://github.com/nodus-rs/nodus)), but Renovate supports none of them, and the first two leave files out of a skill's folder.

**If APM is ever dropped, [vendir](https://github.com/carvel-dev/vendir) is the fallback.** It meets every hard criterion, Renovate has a manager for it, and this repo already uses it for vendored code. Its cost is a second pin for LID in every template.

### What the verdict changes

**In the HLD** (to be made by the slice that takes up AD-435, not by this note):
- *Key Design Decisions, "Template skills are pinned by the template and installed from its lock file"*: `targets: [claude]` becomes `targets: [agent-skills]`. Skills deploy to `.config/<template>/.agents/skills/`. The sentence on each template keeping the skills loose "through its own APM pin or the form of its manifest" takes this way in place of the second, which doesn't work in a template: with the object form in its manifest, 1.0.2 still makes LID a native plugin (Limitations, Runs of APM).
- *The skills layout in the same section*: the template's links, and the rule links, point into `.agents/skills/`. In this repo, LID's skills become real folders in `.agents/skills/`, with the links in `.claude/skills/`: the reverse of today. The sentence "APM deploys only to its `claude` target" changes, while its reason (one target, so one copy) holds.
- *"Claude Code hooks ship in the plugin"*: nothing beyond what AD-584 already changes. Under `agent-skills` APM deploys skills only, so it merges no hooks into a `settings.json` beside the manifest.

**In AD-435,** which now carries this route:
- It no longer needs the object form, so it no longer waits on Renovate (AD-304). A manifest that lists `agent-skills` alone goes through Renovate's own command and then a fresh frozen install with LID loose (run with 1.0.2).
- The repo-setup LLD rejected this target because it "would install a second copy of every skill". That doesn't hold when it is the only target.
- **What constrains the order of the move** (the order is an open design question, below):
  - *A package and its consumer must share a target.* Otherwise the package is skipped, with a warning and exit status 0 (run both ways with all three versions). So no consumer can move before a release that lists `agent-skills`. At a release that drops `claude`, each template, and each repo that installs the package from its own `apm.yml`, has to change its `targets` in the commit that moves its pin.
  - *Listing both targets doesn't get this repo past 0.36.* Renovate's `apm install --no-frozen` passes no target, so 1.0.2 makes LID a native plugin, and `apm install --frozen --target agent-skills` then fails on that lock (run).
  - *The lock file moves with the APM version.* 1.0.2 writes lock format 4, which 0.35.1 and 0.36.1 refuse (run), and 0.37.0 to 0.39.1 refuse any lock a newer APM wrote (`docs/src/content/docs/reference/compatibility.md:121-123` at c4c9fcd). Every APM that reads the new lock has to be 0.39.2 or later.
  - *Existing checkouts hold the old layout.* In this repo the frozen install fails over the links `mise run skills` made in `.agents/skills/`. Once they are gone it passes, but the old skill folders stay, as they would in a consumer's `.config/<template>/.claude/skills/` (run with 1.0.2).

**A reason to move soon:** Renovate's manager asks for APM 0.39.2 or later, "both for Renovate and in your repository" ([its readme](https://docs.renovatebot.com/modules/manager/apm/)), and this repo is on 0.36.1.

## Candidates and matrix

Ranked shortlist, by hard criteria met and then preferences:
1. **[APM](https://github.com/microsoft/apm).** All five hard criteria, and the only candidate with both a Renovate manager and dependency resolution. *What would change its rank:* native plugins extended to the `agent-skills` target, or AD-584's live test failing.
2. **[vendir](https://github.com/carvel-dev/vendir).** All five hard criteria and a Renovate manager. It knows nothing of skills, so LID needs its own pin in each template, and it keeps no hash of each file. *What would change its rank:* dropping LID as a dependency of the package.
3. **[mise `[skills]`](https://github.com/jdx/mise).** All five hard criteria, in a tool every consumer already has. It makes and prunes the skill links itself, which would end the hand edit to each template's links when a release adds a skill. Against it: it is experimental, its links leave the repo so the rule links would need an approval, and Renovate doesn't read its pins. *What would change its rank:* leaving experimental, with links or copies that stay in the repo.
4. **[Vercel's skills CLI](https://github.com/vercel-labs/skills).** Its lock file now pins commits. It needs Node, has no Renovate manager and delivers no hooks.
5. **The package managers that register hooks:** [palm](https://github.com/PalionTech/palm), [kendex](https://github.com/vanillagreencom/kendex), [nodus](https://github.com/nodus-rs/nodus). Closest to P4; each fails or doesn't show H3, and none has a Renovate manager. *What would change their rank:* whole-folder copies, and a wider user base.

| Candidate | Class | License (file at commit) | Reason |
|---|---|---|---|
| [APM](https://github.com/microsoft/apm) | adopt (already adopted) | Apache-2.0 (`LICENSE` at c4c9fcd, v1.0.2) | See the Verdict |
| [vendir](https://github.com/carvel-dev/vendir) | adopt only if APM is dropped | Apache-2.0, without the optional appendix (`LICENSE` at d0d0d72) | Meets every hard criterion; no dependency resolution |
| [mise `[skills]`](https://github.com/jdx/mise) | borrow ideas; watch | MIT (`LICENSE` at ca5460c, v2026.12.23) | Experimental; links leave the repo; pins invisible to Renovate. Borrow its links that follow the package's list of skills |
| [Vercel's skills CLI](https://github.com/vercel-labs/skills) | reject | MIT (`LICENSE` at d39719a) | Skills only; Node; no Renovate manager |
| [palm](https://github.com/PalionTech/palm) | borrow ideas | MIT (`LICENSE` at 9229679) | Merges a package's hooks into settings and writes rules, all committed. Drops `tests/` and `fixtures/` from a skill; one release, no stars. Borrow its consent to a hook by content hash, kept in the lock |
| [kendex](https://github.com/vanillagreencom/kendex) | borrow ideas | MIT (`LICENSE` at 59665c3) | Portable committed lock; registers hooks through `$CLAUDE_PROJECT_DIR`. Hooks are packages of their own, outside skill folders; expects installed files to be committed |
| [nodus](https://github.com/nodus-rs/nodus) | reject | Apache-2.0, without the optional appendix (`LICENSE` at 4c16d4e) | Hooks as a generated plugin inside the repo. No release since 2026-06-02, no push since 2026-07-28 |
| [Agenteca ahub](https://github.com/Agenteca/agenteca-cli) | reject | Apache-2.0 (`LICENSE` at 9cfcb00) | A second client for APM's files. Skips a hook that runs a script from the package; seven weeks old |
| [mars-agents](https://github.com/haowjy/mars-agents) | reject | MIT (`LICENSE` at 1bd5753) | Hooks go to `settings.local.json` with absolute paths, so each worktree installs its own |
| [CAPA](https://github.com/infragate/capa) | reject | MIT (`LICENSE` at f98d2f2) | Hook scripts live under the user's home; the install starts a local server |
| [dotagents](https://github.com/getsentry/dotagents) | reject | MIT (`LICENSE.md` at 7e5e8d2) | H2: its lock's commit is "informational only", and `--frozen` is a deprecated no-op |
| [rulesync](https://github.com/dyoshikawa/rulesync) | reject for this need | MIT (`LICENSE` at 8ce4511) | H3: strips fetched frontmatter to a fixed list of fields. Takes no hooks from remote sources, on purpose. Still "borrow ideas" for rule files in the earlier note |
| [AgentsMesh](https://github.com/sampleXbro/agentsmesh) | reject for this need | MIT (see the earlier note) | Remote packs can carry hooks, off until the repo opts in; no Renovate manager; owns `CLAUDE.md` whole |
| [agent-deck](https://github.com/tilap/agent-deck) | reject | MIT (`LICENSE` at 2c8a433) | Hooks need a per-machine registration for each checkout path |
| [renkei](https://github.com/MeryllEssig/renkei) | reject | MIT (`LICENSE` at d75757e) | Packages need its own manifest and hook format; no push since 2026-07-21 |
| [skm](https://github.com/higamigu/skm) | reject | MIT (`LICENSE` at c832596) | Two weeks old; hooks are declared by the consumer; no rules |
| [skillfold](https://github.com/byronxlg/skillfold) | reject | MIT (`LICENSE` at cbc7532) | Skills and rules with a lock, but no hooks, and each rule is declared by the consumer |
| [skillpm](https://github.com/sbroenne/skillpm) | borrow ideas | MIT (`LICENSE` at 62d456f) | Skills as npm packages, which any dependency bot updates; needs npm publishing and Node |
| [adg](https://github.com/RbBtSn0w/adg), [verger](https://github.com/odiumuniverse/verger), [agentbundle](https://github.com/eugenelim/agent-ready-repo) | reject | MIT (9485272); MIT (98214a0); MIT or Apache-2.0 (96e84bd) | User-level registration (adg, verger); no lock-based install found (agentbundle) |
| Claude Code marketplace plugins declared in a repo's settings (native) | reject | proprietary harness | Each person installs them in each clone; Anthropic-hosted cloud sessions don't add a repo's marketplaces |

Claude Code's [skills-folder plugins](https://code.claude.com/docs/en/plugins/loading) are also native. They load what an installer has placed, so they are how the hooks reach the harness under the verdict, not a rival to it.

**Also read and failing a hard criterion:** [cleo](https://github.com/Surt/cleo) (GPL-3.0-or-later), [aix](https://github.com/a1st-dev/aix) (its lock only detects changes), [Brattlof/skillet](https://github.com/Brattlof/skillet) and [sx](https://github.com/sleuth-io/sx) (user-level state), [`gh skill`](https://cli.github.com/manual/gh_skill) in the [GitHub CLI](https://github.com/cli/cli) (a preview whose lock lives in the home directory), [omnidev](https://github.com/frmlabz/omnidev) and [qwexvf/apm](https://github.com/qwexvf/apm) (no license file), [atlana-station](https://github.com/atlana-ai-hq/atlana-station) (its README gives no restore from the lock, and its hooks call a binary at a path recorded on each machine), and [mise-backend-plugin-skills](https://github.com/ShipWorthyAI/mise-backend-plugin-skills) (installs only from an interactive Zsh prompt).

**Seen, not classified:** about 110 more tools, most of them skills-only managers with a lock file, such as [skillshare](https://github.com/runkids/skillshare), [skillfile](https://github.com/eljulians/skillfile), [skillcask](https://github.com/GetResponse/skillcask) and [skillbarn](https://github.com/shbernal/skillbarn). By their descriptions, most offer no more than vendir does here: a pinned copy of skill folders. Some also name hooks or rules, such as [aspm](https://github.com/arkylab/aspm), [skillkeeper](https://github.com/lorem-dev/skillkeeper), [HarnessKit](https://github.com/RealZST/HarnessKit), [cldpm](https://github.com/transilienceai/cldpm) and [dotai](https://github.com/rokurokulab/dotai), and were not read further. The READMEs of [repertoire-ai](https://github.com/phillarmonic/repertoire-ai) and [universal-agent-plugins](https://github.com/777genius/universal-agent-plugins) were read: neither brings hooks to a Claude Code project.

### Matrix

The first three were verified in source and, for APM and mise, by running them. The rest are from docs and READMEs unless a source line is cited.

| Candidate | H1 | H2 | H3 | H4 | H5 |
|---|---|---|---|---|---|
| [APM](https://github.com/microsoft/apm) 1.0.2, `agent-skills` target | native | native: commit and file hashes in `apm.lock.yaml`; `--frozen` verifies them (run) | native: nested plugin, hooks and rules arrived (run) | native: a frozen install changed no tracked file (run). An unfrozen first install of a new project adds a block to the root `.gitattributes`, with a documented opt-out | native: frozen install in a linked worktree, then `apm audit --ci` passed (run) |
| [vendir](https://github.com/carvel-dev/vendir) | native | native: `vendir sync --locked` applies the lock's commit (`pkg/vendir/cmd/sync.go:100-111` at d0d0d72) | native: without `includePaths` every file is kept (`pkg/vendir/directory/file_filter.go:19-71`) | native when it owns its directory: it deletes the managed directory before replacing it (`pkg/vendir/directory/staging_dir.go:132-166`), so it must never manage `.claude/skills/` itself | native: one binary and a committed lock (not run) |
| [mise `[skills]`](https://github.com/jdx/mise) 2026.12.23 | native | native: commit and checksum per skill in `mise.lock` (run) | native: nested plugin, hooks and rules arrived (run). Symlinks are left out and files are not executable (docs) | native: left a hand-written skill alone (run). With automatic sync it also linked mise's own skill into `~/.claude/skills` (run) | native: installed in a linked worktree (run) |
| [Vercel's skills CLI](https://github.com/vercel-labs/skills) | native | native: `commit` in `skills-lock.json` | partial: leaves out `metadata.json` (`src/skills/hash.ts:8-13` at d39719a) | native | unverified |
| [palm](https://github.com/PalionTech/palm) | native | native | extensible, size unknown: drops test and fixture folders at any depth (`src/domain/skill-copy.ts:34-60` at 9229679) | native | native: output is committed |
| [kendex](https://github.com/vanillagreencom/kendex) | native | native ([D001](https://github.com/vanillagreencom/kendex/blob/main/docs/decisions/D001-portable-lock.md)) | extensible, size unknown: drops top-level `tests`, `evals` and `DEVELOPMENT.md` (`crates/core/src/source_read.rs:105` at d9fbe43) | native | native |
| [nodus](https://github.com/nodus-rs/nodus) | native | native | unverified | native | unverified |
| [Agenteca ahub](https://github.com/Agenteca/agenteca-cli) | native | native | unverified | unverified | native |
| [mars-agents](https://github.com/haowjy/mars-agents) | native | native | unverified | unverified | partial: each worktree needs its own sync for hooks |
| [CAPA](https://github.com/infragate/capa) | native | native | unverified | unverified | partial: state under the user's home |
| [dotagents](https://github.com/getsentry/dotagents) | native | unsupported (`packages/dotagents/src/lockfile/schema.ts:29`; `specs/SPEC.md:574` at 7e5e8d2) | unverified | unverified | unverified |
| [rulesync](https://github.com/dyoshikawa/rulesync) | native | native | partial: drops frontmatter fields (`docs/guide/declarative-sources.md:117` at 8ce4511) | extensible, small (the earlier note) | native |
| [AgentsMesh](https://github.com/sampleXbro/agentsmesh) | native | native | unverified | extensible, small (the earlier note) | native |
| [agent-deck](https://github.com/tilap/agent-deck) | native | native | partial: normalizes the package | native | partial |
| [renkei](https://github.com/MeryllEssig/renkei) | native | native | unverified | partial | unverified |
| [skm](https://github.com/higamigu/skm) | native | native | unverified | unverified | native |
| [skillfold](https://github.com/byronxlg/skillfold) | native | native | unverified | native | native |
| [skillpm](https://github.com/sbroenne/skillpm) | native | native: npm's lock | unverified | unverified | unverified |
| [adg](https://github.com/RbBtSn0w/adg) | native | unverified | unverified | unverified | partial |
| [verger](https://github.com/odiumuniverse/verger) | native | native | unverified | unverified | unverified |
| [agentbundle](https://github.com/eugenelim/agent-ready-repo) | native | partial | unverified | native | unverified |
| Claude Code marketplace plugins | n/a (the harness) | partial: pinned by the marketplace, with no lock in the repo | native | native | partial: each clone needs an install |

| Candidate | P1 Renovate | P2 dependencies | P3 subdirectory | P4 registers hooks | P5 cloud | P6 other agents | P7 maturity | P8 runtime |
|---|---|---|---|---|---|---|---|---|
| [APM](https://github.com/microsoft/apm) | native (string pins) | native | native (run) | partial: only for the `claude` target, beside the manifest | partial: needs the SessionStart hook that installs it | native | native: Microsoft; 1.0 on 2026-12-18 | native |
| [vendir](https://github.com/carvel-dev/vendir) | native | unsupported | native (`--chdir`) | unsupported | partial, as APM | native | native: since 2019 | native |
| [mise `[skills]`](https://github.com/jdx/mise) | extensible, small: see Limitations | unsupported | native (run, in `.config/mise/conf.d/`) | unsupported | partial, as APM | native | partial: declared skills date from 2026-12-04 | native |
| [Vercel's skills CLI](https://github.com/vercel-labs/skills) | unsupported | unsupported | unverified | unsupported | partial | native | native | partial: Node |
| [palm](https://github.com/PalionTech/palm) | unsupported (no manager at 97fba23) | unsupported | partial | native | native: committed | native | partial | partial: Node 22 |
| [kendex](https://github.com/vanillagreencom/kendex) | unsupported (no manager at 97fba23) | unverified | unverified | native | native: committed | native | partial: since 2026-03 | native |
| [nodus](https://github.com/nodus-rs/nodus) | unsupported (no manager at 97fba23) | unverified | unverified | native | unverified | native | partial | native |

The candidates classed reject below [nodus](https://github.com/nodus-rs/nodus) have no preference row: each is out on the ground its reason gives.

### Blends considered

- **[APM](https://github.com/microsoft/apm) for skills plus a tool that registers hooks.** AD-584's route needs no second tool.
- **[vendir](https://github.com/carvel-dev/vendir) plus skills-folder plugins.** Works like the verdict, with LID pinned in each template. It is the fallback above.
- **[mise](https://github.com/jdx/mise) for skills plus copier for rules.** Would avoid the approval for rule links, but the rules would then be versioned apart from the skill they govern, against HLD tenet 7.

### Scenario walk

| Scenario | [APM](https://github.com/microsoft/apm), `agent-skills` | [vendir](https://github.com/carvel-dev/vendir) | [mise `[skills]`](https://github.com/jdx/mise) |
|---|---|---|---|
| New repo, one setup command | `apm install --frozen` fills the links the template rendered | `vendir sync --locked` does the same | `mise install` fetches and links |
| A release reaches consumers | Renovate bumps the template's pin and lock; the template release carries both | the same, with LID bumped separately | a custom Renovate manager bumps the `ref`; lock-refresh already runs `mise lock` in safe mode, which locks `github:` sources and refuses `git::` ones (run) |
| Worktree, CI, cloud session | run in a worktree; cloud through the SessionStart hook, probably without the skill's own hooks | the same, not run | run in a worktree; a `github:` source reads through GitHub's API |
| A release adds a skill | each template needs a link added by hand | the same | the link appears by itself |
| The package's rules load at launch | through a link that stays in the repo | the same | the link leaves the repo, so each person must approve it once per project |
| The tool itself is upgraded | APM changes often: 0.36 to 1.0 in a month. 1.0 promises compatibility for its file formats | rare | `mise.lock` moves to a version that older mise releases can't read |

The walk leaves the classifications unchanged.

## Near-fits and gaps

### Near-fit classes

| Class (the hard criteria its members fail) | Member | Verified | After the reading |
|---|---|---|---|
| H3 | [palm](https://github.com/PalionTech/palm), [kendex](https://github.com/vanillagreencom/kendex) | no (class provisional) | the exclusion lists were read in source; no reading for an addition point, since a verified candidate is classified adopt |

### Gaps and routes

One, unsettled: a skill's hooks probably don't load in Anthropic-hosted cloud sessions (Limitations, docs only). The cause is Claude Code's workspace trust, not APM, and AD-584's tests will settle it. No hard criterion is open, and the partial preference, P4, is met by AD-584's route.

### Upstream receptiveness

None.

### Gap comparison

None: the provisional verdict was adopt.

## Limitations checked in source

Verified:
- **When [APM](https://github.com/microsoft/apm) installs a plugin whole.** Only for targets that load plugins natively, only when the package is a Claude plugin without its own `apm.yml`, and not when the entry selects skills (`src/apm_cli/claude_plugins/admission.py:572-610` at c4c9fcd). This package has an `apm.yml`, so it installs loose even for `claude`; LID has none, so it goes native.
- **The `agent-skills` target** deploys skills and nothing else, to `.agents/skills/` (`src/apm_cli/integration/targets.py:781-801` at c4c9fcd).
- **Runs of APM** 0.35.1, 0.36.1 and 1.0.2, each with its own home folder. They installed this package's v0.4.0 tag and copies of its current tree with three changes: a nested plugin in the session wrap-up skill, no root `hooks/hooks.json`, and `targets` listing both targets or `agent-skills` alone. The consumer's manifest was in `.config/tpl/`, as the templates have it.
  - All three versions install a package that lists both targets, from either kind of consumer, and one that lists `agent-skills` alone, from an `agent-skills` consumer. For a `claude` consumer, 0.35.1 and 0.36.1 leave LID loose and 1.0.2 makes it a native plugin.
  - The object form with `skills: ["*"]` keeps LID loose for a `claude` consumer that depends on LID alone. For one that also depends on this package, 1.0.2 makes LID a native plugin wherever the consumer puts that form, on the package's entry, on one for LID, or on both (v0.4.0, which lists LID as a string).
  - In a fresh scratch copy of this repo, an unfrozen install with 1.0.2 put LID's skills beside the committed links in `.agents/skills/`, also with both targets listed and `--target agent-skills` given.
  - `--root DIR` reads `apm.yml` from the current directory and keeps the lock in `DIR`. `--frozen` fails when the lock is only in the current directory, and an unfrozen install overwrites the lock of a `DIR` that has its own manifest (0.35.1 and 1.0.2).
- **[Renovate](https://github.com/renovatebot/renovate)** (at 97fba23): its apm manager drops object-form entries without a warning (`lib/modules/manager/apm/schema.ts:9`); its mise manager reads tools, tasks and includes, not `[skills]` (`lib/modules/manager/mise/schema.ts:45-51`). No issue or pull request asking for the object form was found (two searches, 2027-01-01).
- **Claude Code 2.1.358 and the nested plugin**, from `claude plugin list`, `details` and `validate` with an isolated configuration, not from a session:
  - It lists `session-wrap-up@skills-dir` as enabled through the template's link, and also through mise's link to a folder outside the repo.
  - In a linked worktree it lists the worktree's own copy once the main checkout is trusted. Trust recorded for the worktree's path alone isn't enough.
  - `details` reports five hook events and no skills, while `validate` names the skill `session-wrap-up:session-wrap-up`. Whether the skill keeps its plain name in a session is for AD-584 to test.
- **[mise](https://github.com/jdx/mise)** delivers no hooks: no match for `PreToolUse`, `SubagentStart`, `hooks.json` or `enabledPlugins` in `src/` or `crates/` (ca5460c). It writes no git exclude block in a linked worktree (`src/skills/exclude.rs:10-12, 53`). Declared skills are marked to be reviewed by mise 2027.12.0 (`crates/mise-config/src/experimental.rs:72`).
- **[dotagents](https://github.com/getsentry/dotagents)** accepts four hook events, without the subagent ones (`packages/dotagents/src/config/schema.ts:152-157` at 7e5e8d2). Its plugins carry hooks, but each person must then add the marketplace and install the plugin in Claude Code (`README.md:195`).
- **[Vercel's skills CLI](https://github.com/vercel-labs/skills)** has no hook support: no match for `PreToolUse`, `SubagentStart` or `settings.json` in `src/` (d39719a).

Docs only:
- A rule link whose target is outside the working directory doesn't load until the person approves external imports for the project ([memory](https://code.claude.com/docs/en/memory)).
- Skills-folder plugins load only from the session's primary working directory, only in a trusted folder, and not where managed settings block them ([plugin loading](https://code.claude.com/docs/en/plugins/loading)).
- Anthropic-hosted cloud sessions don't add a repo's marketplaces, and start without workspace trust ([cloud environments](https://code.claude.com/docs/en/cloud-environments)). So a skills-folder plugin probably doesn't load there, which AD-584 already treats as a possible gap.
- Renovate's lock-file maintenance can move [mise](https://github.com/jdx/mise) skills, through `mise lock --bump`, once `MISE_EXPERIMENTAL=1` is set in Renovate's environment (`docs/dev-tools/skills.md:921-927` at ca5460c).
- [rulesync](https://github.com/dyoshikawa/rulesync) installs no hooks, MCP servers or permissions from remote sources (`docs/guide/declarative-sources.md:115` at 8ce4511).
- Of the other tools in the earlier note, [AgentsMesh](https://github.com/sampleXbro/agentsmesh) takes hooks from remote packs once the repo opts in. [harnesspm](https://github.com/tenphi/harnesspm) keeps a package's hooks off until the package is trusted. [ai-rulez](https://github.com/Goldziher/ai-rulez) generates hooks. The READMEs of [AGENTS.lock](https://github.com/luml-ai/AGENTS.lock) and [grimoire](https://github.com/grimoire-rs/grimoire) don't mention them.

Could not verify:
- Whether [ai-rulez](https://github.com/Goldziher/ai-rulez) takes hooks from a remote include.
- A live session, a cloud session and a real Renovate pull request with the `agent-skills` target.
- [vendir](https://github.com/carvel-dev/vendir) and Renovate's vendir manager on this package: read, not run.
- That Dependabot updates APM pins, as web search summaries report.
- `YosefHayim/dufflebag` and `anthropics/pacc`, which registries list: 404 on each request on 2027-01-01. `ChillCrabLtd/agpack` is an empty repository.

## Coverage ledger

| Route | State | Queries or reason | Setup |
|---|---|---|---|
| The stack itself | searched | APM 1.0.2 source, docs and changelog, with runs; mise 2026.12.23 `[skills]`, with runs; Renovate's apm, mise and vendir managers; Claude Code's plugin, skills, memory, worktree and cloud pages; copier-python's template | — |
| Earlier notes and decisions | searched | the shared-guidance note, the process-component decision, the repo-setup design; every serious candidate's name over `docs/` | — |
| GitHub repository search | searched | 52 searches over six rounds, such as "skills package manager agent", "skills lockfile", "claude hooks manager", "agent skills hooks lockfile", "renovate agent skills", and four more in the cross round ("vendor agent skills lockfile", "harness manager skills hooks committed" and others). Broad ones were read to their first page only | — |
| GitHub topics | searched | 53, lookups included: agent-skills, skill-manager, claude-code-hooks, agent-package-manager, skills-lock, openapm and candidate names | — |
| GitHub topics for agent skills | searched | 11, such as "topic:agent-skills lockfile", "topic:agent-skills hooks install" | — |
| GitHub code search | searched | 21, such as `"skills-lock.json" "renovate"`, `"dotagents" "rulesync" "apm"`, `"nodus.toml"`, each in READMEs | — |
| GitLab search | searched | 11 searches and two topics ("agent skills", "claude hooks", "agent package manager" and others) | — |
| Codeberg search | excluded | Blocks scripted clients. Web search stood in with four queries aimed at it, which ignored `site:` and found no such tool there | — |
| npm | searched | 28 texts in four rounds, and four in the cross round | — |
| PyPI | searched | five patterns over pipseek's index; one pattern's output was cut at 150 lines | — |
| PyPI's BigQuery table | excluded | The need isn't for a Python package | — |
| crates.io | searched | 16 queries ("skills lockfile", "claude hooks", "agent package manager" and others) | — |
| lib.rs | excluded | Blocks scripted clients; crates.io searched | — |
| Language registries | excluded | The need names no language | — |
| Homebrew formulae | searched | one alternation of synonyms over name and description | — |
| nixpkgs | searched | one alternation over name and description | — |
| LibHunt | searched | alternatives pages for APM, skillshare, rulesync, sx, skillfile, vendir and dotagents | — |
| AUR | searched | "agent skills", "skill manager", "claude code", "agent package manager", "skills" | — |
| ecosyste.ms | searched | three searches and five keywords, such as `skill-manager` and `claude-code-hooks`. Data from [ecosyste.ms](https://ecosyste.ms), CC BY-SA 4.0 | — |
| Cross-language equivalents | searched | "OpenAPM compatible implementations", "APM reimplementation bun node" | — |
| Awesome lists, and those for agent skills | searched | the lists naming 11 candidates, through ecosyste.ms; "awesome agent skills managers", "awesome claude code hooks" | — |
| alternativeto.net | excluded | Answers automated clients with a challenge; web search for alternatives to APM instead | — |
| General web search | searched | about 20 queries, such as "install Claude Code hooks from remote git package with lock file" and "vendoring tool copy directory from git repo lock file Renovate" | — |
| Hosted services | excluded | The package is a public git repository, and the need is a local, reproducible install. One query named Tessl, JFrog and Cloudsmith, whose docs weren't read | — |
| Skill directories | searched | skills.sh: four queries | — |
| Claude Code plugin marketplaces | searched | two patterns over Anthropic's marketplace file | — |
| Anthropic's skills repo | searched | its 19 skills by name; no installer | — |
| MCP Registry, PulseMCP | excluded | The need isn't an MCP server | — |
| aitoolnet.com | searched | sitemap names matching skill, hook and agent package words; first 60 matches read | — |
| Literature routes | excluded | No question about an approach: software implements every requirement | — |

## Snowball rounds

- **Rounds 1 to 6** started from the tools named in AD-585 and the earlier note, on two sets of services side by side: GitHub's searches in six rounds, and everything else in five.
  - GitHub's searches added [palm](https://github.com/PalionTech/palm), [agent-deck](https://github.com/tilap/agent-deck), [renkei](https://github.com/MeryllEssig/renkei), [skm](https://github.com/higamigu/skm), [skillfold](https://github.com/byronxlg/skillfold), [skillpm](https://github.com/sbroenne/skillpm), [adg](https://github.com/RbBtSn0w/adg) and [verger](https://github.com/odiumuniverse/verger).
  - The other services added [vendir](https://github.com/carvel-dev/vendir), [CAPA](https://github.com/infragate/capa), [mars-agents](https://github.com/haowjy/mars-agents) and [agentbundle](https://github.com/eugenelim/agent-ready-repo).
  - Both found [kendex](https://github.com/vanillagreencom/kendex), [nodus](https://github.com/nodus-rs/nodus) and [ahub](https://github.com/Agenteca/agenteca-cli).
  - The last round on each set added none.
- **The cross round** searched each set's services for the other's finds. It added no serious candidate, only more skills-only managers, so the search stopped there, below the cap of ten.

## Open design questions

| Question | Candidate or custom piece, and the cost it bears on | Options seen | What would settle it | Design work that will decide it |
|---|---|---|---|---|
| In what order the package, this repo and its consumers move to `agent-skills` | [APM](https://github.com/microsoft/apm): the work of moving past 0.36 (Verdict) | the package lists both targets for a time; one release replaces `claude` with `agent-skills` | which repos install the package, and the constraints under "In AD-435" | AD-435 |

## Refresh trigger

Search again on any of these:
- AD-584's live test fails, so hooks can't arrive inside a skill's folder.
- APM changes the `agent-skills` target: plugins installed whole for it, or folders no longer copied whole.
- mise `[skills]` leaves experimental, or Renovate reads its pins.
- Commit gates (AD-215) need hooks that belong to no skill. [palm](https://github.com/PalionTech/palm), [kendex](https://github.com/vanillagreencom/kendex) and [nodus](https://github.com/nodus-rs/nodus) are then the first to read.
- A Renovate manager appears for any other tool above.
