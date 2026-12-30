---
parent: high-level-design
prefix: SETUP
---

# This repo's own setup

## Context and Design Philosophy

The HLD's decisions on template skills and LID pin bumps reach consumers through copier-python, which renders the manifest, lock file, links, tasks and hook into each of them. This repo doesn't apply that template to itself yet, so it carries the same setup by hand, in the form a repo without a template takes: the manifest sits at the repo root, and there's no `.config/<template>/` directory. Once the template applies itself here, this node shrinks to what the template doesn't cover.

This repo's root `apm.yml` has a second job: because the repo root is the skills package, the same manifest is the package's dependency list. Every template that pins the package installs the LID plugin listed here, so the LID version this repo pins is the one every consumer runs, and anything added to the manifest's `dependencies` reaches them all.

The setup has one rule: a fresh clone plus `mise run setup` locally, the SessionStart hook in a cloud session, or `mise run check` in CI each leaves the repo with the same tools and skills, from committed pins and lock files.

## Skills layout

| Path | Contents |
|---|---|
| `skills/<name>/` | The source of each skill developed here: the skills package's skills |
| `.claude/skills/` | A real directory. For each skill in `skills/`, a committed relative link `<name>` to `../../skills/<name>`. LID's installed skills, as real directories, gitignored |
| `.agents/skills/` | A real directory. For each skill in `skills/`, a committed relative link `<name>` to `../../skills/<name>`. For each skill LID's package deploys, a committed relative link `<name>` to `../../.claude/skills/<name>` |
| `.claude/rules/` | A real directory. For each skill in `skills/` that has a `rules/` folder, a committed relative link `<name>` to `../../skills/<name>/rules`: the `delivery-loop` skill's always-loaded core ([design](../delivery-process/delivery-loop/delivery-loop-design.md)) and the prior-art search skill's trigger rule ([design](../prior-art-search/prior-art-search-design.md)) |
| `apm.yml` | `targets: [claude]` and one dependency, `jszmajda/lid/plugins/linked-intent-dev#vX.Y.Z`, under `dependencies` (not `devDependencies`, which APM doesn't install for a package's users) |
| `apm.lock.yaml` | The lock file `apm install` writes: each package's commit, and each deployed file and its hash |
| `.gitignore` | `apm_modules/` (APM adds it on install), `/.claude/skills/*`, and a `!/.claude/skills/<name>` line for each skill in `skills/` |

Every skill developed here is a package skill, which consumers load under Claude Code and other agents alike, so each gets both links. The links into `.claude/skills/` for LID's skills let other agents here use LID too. Until the first install they point nowhere, as a consumer's template links do.

"LID's skills" means the skill directories the lock file's LID entry lists in its `deployed_files` (the entries of the form `.claude/skills/<name>`). A real directory in `.claude/skills/` that isn't one of them, such as a skill a newer LID release dropped, is left behind by APM, which removes only what its lock file records. The layout test reports it so a person deletes it. A skill developed here can't share a name with one of LID's: both would claim the same `.agents/skills/<name>`, and the layout test fails on the clash.

The links in `.claude/rules/` load the rule files these skills ship at launch, through the same source the skill links reach, so this repo runs on the rules it ships. They resolve in a fresh clone, since their targets are tracked. A skill that gains a `rules/` folder gains its link here in the same change, and the layout test fails until it does. Any other link directly in `.claude/rules/` must only resolve, so one left behind when a skill loses its folder fails too. This repo may keep rule files of its own there, which the test doesn't check.

The ignore rule ignores everything in `.claude/skills/` and re-includes the links to this repo's own skills, so a skill a later LID release adds is ignored with no edit. Each skill added to `skills/` adds its `!` line along with its two links, and removing a skill removes all three.

## Installing skills

`mise.toml` pins `apm` (mise's `github:microsoft/apm` backend) with the other tools, and `mise.lock` records its download URL and checksum. These tasks use it:
- **`skills`** runs `apm install --frozen` at the repo root. It installs exactly what `apm.lock.yaml` records, restores any deployed file whose content differs from its locked hash, and fails when `apm.yml` and the lock file disagree. It depends on nothing but the `apm` tool.
- **`setup`** runs `mise install`, then `skills`, then `prek install -c .config/prek.toml`. Re-running it after a LID bump installs the new skills.
- **`test`** depends on `skills` as well as `sync`, because the layout tests resolve links into the installed skills. `check` depends on `test`, so `mise run check` installs the skills in CI and locally alike, and the CI workflow needs no step of its own.

A frozen install fetches by git from `github.com` and doesn't use GitHub's API (tested with APM 0.33.0 from an empty cache, behind a proxy refusing `api.github.com`). With the packages already in APM's cache, it needs no network at all, so a local `mise run test` works offline once the skills have been installed once. A first install with no network fails, and so does `test`.

Renovate's apm manager bumps the LID pin in `apm.yml` and, because the lock file sits beside it, runs `apm install` and commits the updated lock file in the same PR. That PR then reaches the LID version gate below.

APM 0.37 and later install a dependency that is a Claude Code plugin, as LID's package is, as a native plugin: whole, under `.agents/plugins/`, and declared in `.claude/settings.json`, rather than as loose skills in `.claude/skills/`. APM's docs report that native plugins don't load in git worktrees or in non-interactive `claude -p` runs, and this repo's sessions use both. A dependency stays loose only with a `skills:` selection, which needs APM's object form of the dependency (`git:`, `path:`, `ref:`), and Renovate's apm manager reads only the string form (Renovate 45.12.1, and its main branch on 2026-12-05). So `mise.toml` pins APM below 0.37, and a package rule in `.github/renovate.json` keeps Renovate's updates of that pin below 0.37 too. The pin also sets the APM that Renovate's apm manager runs to rewrite the lock file in a LID bump, since Renovate's mise manager hands the versions `mise.toml` pins to the other managers in its directory (Renovate 45.12.1, `manager/mise/extract.js` and `resolveToolConstraint` in `manager/util.js`).

## LID version gate

A test reads the `## LID` block of `AGENTS.md` (which `CLAUDE.md` links to) and the `apm.lock.yaml` entry whose `repo_url` is `jszmajda/lid` and whose `virtual_path` is `plugins/linked-intent-dev`. It compares the two versions by major.minor, as LID does: the first two dot-separated parts, each a run of digits. It fails:
- while the block's `- Version:` and the entry's `version` differ in major.minor, with a message naming both versions and `/update-lid`;
- when either version doesn't start with a major.minor (such as `v1.4.0` or `1`), or the entry's `version` isn't a string, with a message naming each unreadable version;
- when there's no such entry, no `## LID` block, or no `- Version:` bullet;
- when there's more than one `## LID` block, or more than one `- Version:` bullet in it.

The test runs in `check`. A minor or major LID bump fails it until someone runs `/update-lid` on the PR's branch and pushes the walk, and the shared preset holds that PR for a person to merge. The gate catches a forgotten walk, not an unfinished one: it passes as soon as the bullet names the new major.minor. A patch bump passes with the bullet unchanged, as `/update-lid` leaves it: LID treats a patch difference as current, and rewrites `- Version:` only when it applies a convention update. A bullet whose major.minor is newer than the lock's fails too; `/update-lid` then tells the person to update their LID plugins.

A LID release that adds or removes a skill also needs its `.agents/skills/` link added or removed by hand, on the same PR. The layout test fails until the links match, naming each missing or extra link.

## Cloud sessions

`.claude/settings.json` registers one SessionStart hook, `.claude/hooks/session-start.sh`, with no matcher, so it runs on every session source (startup, resume, clear, compact and fork). The script:
1. exits 0 at once unless `CLAUDE_CODE_REMOTE` is `true`, so local sessions keep the developer's own mise;
2. installs mise at the version in its `MISE_VERSION` line into `~/.local/bin`, unless that version is already there. It downloads the Linux x86-64 release archive and its `SHASUMS256.txt` from mise's GitHub release, and verifies the archive before unpacking it. A checksum file with no line for the archive is a failure;
3. enters the project directory (an unset or missing `CLAUDE_PROJECT_DIR` is a failure), runs `mise trust` there, then `mise install apm` and `mise run skills`, then `mise install` for the remaining tools. The skills go first, so a failure in an unrelated tool still leaves the session its skills. `mise run` normally installs every missing tool in the config before running a task, and stops if one fails, so the hook runs `skills` with `MISE_TASK_RUN_AUTO_INSTALL=false`;
4. appends a `PATH` line for mise and every pinned tool to `CLAUDE_ENV_FILE`, unless the file already holds that exact line, so later commands can call `ruff` or `lidc` directly. In a cloud session, an unset `CLAUDE_ENV_FILE` is a failure;
5. prints one JSON object to stdout, `{"hookSpecificOutput": {"hookEventName": "SessionStart", "reloadSkills": true}}`, and exits 0.

Claude Code discovers skills before SessionStart hooks finish, so without `reloadSkills` the skills the hook installs could be missing at the first prompt. With it, Claude Code re-scans the skill directories once the hooks complete (verified in a cloud session on 2026-10-26: LID's skills, installed by the hook, were listed at the first prompt). Claude's first response waits for SessionStart hooks, so the tools and skills exist before the agent's first turn. Since stdout carries that object, every command the script runs sends its own output to stderr.

On any failure, the script runs no later step. It prints the same object with an `additionalContext` field naming the step that failed and what is missing, and exits 0. Claude Code adds a SessionStart hook's output to Claude's context only when the hook exits 0; on a non-zero exit, only the user sees a notice, and the session goes ahead either way. The notice therefore reaches the agent that would otherwise hit the missing tools, and the agent tells the user. The object still asks for a re-scan, because a failure after the skills step leaves them installed. An exit trap prints the object, with a notice, even when the script stops outside its defined steps.

The hook serves cloud sessions started on a repository, such as those at claude.ai/code. A thread in a claude.ai Project loads neither project skills nor project hooks, so it gets none of this setup.

A fresh container pays about 30 seconds; a reused one about a second, since each step skips what's already installed. Claude Code's default timeout for a command hook, 600 seconds, leaves ample room, so the registration sets none. The cloud environment's network policy must allow GitHub (releases and git), `nodejs.org`, npm and PyPI. mise installs its GitHub-hosted tools from the URLs in `mise.lock`, and a full `mise install` succeeded in a cloud session whose proxy refuses other repositories' API calls.

`MISE_VERSION` must equal the `version:` input of every `jdx/mise-action` step in `.github/workflows/`. This repo's `.github/renovate.json` adds a regex manager that reads `MISE_VERSION=` in the hook as the `jdx/mise` GitHub release, the dependency Renovate already bumps in the workflows. Updates of one dependency with the same datasource and version share a branch, so a mise release bumps both in one PR. If they ever split, the equality test fails both PRs rather than letting one merge.

## Running the evals

The repo root is the skills package, so `claude plugin eval .` treats the whole working tree as the plugin. That includes gitignored working files such as `tmp/` scratch, `.venv/` and clones read during prior-art searches. The runner refuses a plugin directory with more than 20,000 entries, counting gitignored ones ([tool feedback](../../tool-feedback/claude-plugin-eval.md)). So the **`eval`** task runs the evals from a copy that holds only what the plugin is made of:

1. It empties a fixed directory, `agentic-development/eval-plugin` under the user's cache directory (`$XDG_CACHE_HOME` when that is an absolute path, otherwise `~/.cache`, as the XDG Base Directory spec says). Then it copies into it every file git lists as tracked or untracked and not ignored (`git ls-files --cached --others --exclude-standard`), skipping listed files that the working tree has deleted, and copying links as links. Uncommitted changes are included, so a run tests the plugin as it would be committed.
2. It runs `claude plugin eval .` in the copy, with `TMPDIR` set to a directory of its own ([below](#where-the-runs-write)), and with the pinned models ([The eval models](#the-eval-models)) and then the task's arguments appended: `mise run eval -- --eval-dir evals/prior-art-search --case settings-canary …`.
3. It copies every results directory the run created back to the same path in this repo (`evals/<skill>/results/<run>/`, or `evals/results/<run>/` for a run over the whole suite, both gitignored), then exits with the runner's status. A failed copy-back is reported on stderr and doesn't change that status.

The directory is fixed rather than new each time, so the runner's plugin-trust prompt, and anything else keyed to the path, carries over between runs. Two runs can't share it, so the script holds an advisory `flock` on a lock file beside it, `eval-plugin.lock`, from before it lists the files until it exits (a crash releases it), and refuses to start while another run holds it. A Ctrl-C reaches the runner and the script alike, so the script ignores SIGINT from starting the runner until its results are copied back; a second Ctrl-C can't leave a half-copied run in the repo, which later runs would skip as existing. A previous copy is cleared even when the runner's sandbox left read-only files in it. The lock is advisory, so deleting `eval-plugin.lock` during a run would let a second run start on the same copy; nothing in the task deletes it. A file that can't be copied stops the run before the runner starts, since an incomplete plugin would give misleading results. Copying results back tries every new results directory even after one fails, and skips any directory that already exists in the repo. Copies keep permission bits, so scaffold scripts stay executable, and links keep their targets as written; this repo's links are relative and point inside it. The repo has no submodules; a listed directory, such as a submodule's or a nested repo's path, becomes an empty directory in the copy. The task is a Python script, `scripts/run_evals.py`, run with `uv run`, so the strict profile lints it and its tests can stub `claude`.

### Where the runs write

The runner makes a directory for each run under `$TMPDIR`, and its sandbox denies the run's shell every write under `/tmp`, where that directory lands by default ([tool feedback](../../tool-feedback/claude-plugin-eval.md)). So the script starts the runner with `TMPDIR` set to `eval-tmp`, beside the eval copy, whatever `TMPDIR` the script was started with, and creates the directory when it's missing. If it can't, the run stops before the runner starts. A cache directory that is itself under a path the sandbox denies (`/tmp`, `/var/tmp`, `/dev/shm`) brings the problem back; the script doesn't check for one.

The runner deletes each run's directory when the run ends, unless the arguments include `--keep-temp`. The kept ones stay in `eval-tmp` for triage until someone deletes them: the script never empties it.

### The eval models

`evals/models.toml` pins the two models the evals use, each by its version ID:

```toml
model = "claude-sonnet-5-6"        # the model under test
judge_model = "claude-sonnet-5-6"  # the judge of `llm` graders
```

The script reads the file in the working tree and passes the runner `--model` and `--judge-model` with these values. It leaves out either option that the task's arguments already name, as `--model <id>` or `--model=<id>`, so a run on another model needs no edit. The two go before the task's own arguments, so they can't be taken as values of a list option such as `--allow-tools`. In the runner, `--model` wins over a `model:` that a case sets, so no case sets one. When the file can't be read, or doesn't hold both names as non-empty strings, the script stops before it changes the copy, whatever the arguments name.

The models are two settings because a new judge can change the verdict on an unchanged reply. They are versions and not aliases (`sonnet`), so that a result names the model that produced it and a new release changes nothing by itself. A switch ends comparability with the results recorded before it, which stay as they are; [the evals README](../../../evals/README.md#switching-models) says which cases to run again.

**Noticing a new version.** This repo's `.github/renovate.json` reads the two IDs with a regex manager and looks them up in a custom datasource over [models.dev](https://models.dev)'s public list, which needs no key. A package is a model family (`claude-sonnet-`), so an update is a newer version of the same family and never another family's. The manager and its versioning read only undated IDs (`claude-sonnet-5`, `claude-sonnet-5-6`): Anthropic also lists some versions under a dated ID, which names the same model. The update arrives as one PR for the settings that move to the same version, and one package rule keeps it from merging by itself, which the shared preset would otherwise do once CI passes. The PR's text points to the README's section on switching. Its title names the full version. Renovate's default title for a major update names only the major (`to v6`), and once a PR is closed Renovate opens no other with the same branch and title, so closing the PR for `claude-sonnet-6` would silence 6.1 as well. The preset's three-day release delay applies, counted from the release date models.dev gives. When several newer versions are out, Renovate proposes the newest in the pinned major version and, as an update of its own, the newest in a later one.

## Running the tests

The `test` task runs the suite in parallel, as `uv run --locked pytest -n auto`. pytest-xdist, a dev dependency, starts one worker process per logical CPU the process may run on (since psutil isn't installed, it counts the CPU affinity set) and hands each worker its next tests as it finishes the last. That count ignores a container's CPU quota, so where the quota is smaller than the CPUs a process may run on, `PYTEST_XDIST_AUTO_NUM_WORKERS=<count>` sets the number `auto` uses. The suite is about 3,500 tests: run serially on a 4-core, 8-thread laptop it took about 100 s, at one core's worth of CPU; with 8 workers it took about 35 s. GitHub's standard Linux runners give a public repository 4 vCPUs, so CI's `check` gains in the same way.

The flag sits in the task's command rather than in pytest's `addopts`, so running one test file or one test with `uv run pytest`, as agents do while working, starts no workers. Arguments after `--` are appended to the task's command: `mise run test -- -n 0` runs the whole suite serially, for a failure that shows only in one order.

Workers run tests in an order no one chooses, several at a time, so a test can't rely on another test having run, or share files with one: each makes what it writes under its own temporary directory. The tools the tests run keep their own caches outside those directories (Renovate's, mise's and uv's), so concurrent runs of a tool share its cache; the suite passes with them overlapping.

The slowest tests each run a tool whose own run takes seconds. A Renovate run takes about 4 s on a quiet laptop, with no network requests, starting Node and resolving presets; the lock refresh tests marked `network` wait on `mise lock`'s queries. Each such test runs its tool once where it can: input a test only starts from, and that the tool then rewrites, is committed with the tests rather than made by an extra run (the lock refresh LLD's [step tests](../lock-refresh/lock-refresh-design.md) say which of its tests do this). With several workers these tests overlap rather than add up.

## Testing

pytest tests in `tests/test_repo_setup.py` cover:
- the layout: both directories are real; each skill in `skills/` has both links; each of LID's skills has its `.agents/skills/` link; every link is relative and resolves; neither directory holds anything else apart from LID's installed skills in `.claude/skills/`. A link that doesn't resolve fails with a message to run `mise run skills`;
- the rule links: `.claude/rules/` is real and holds a link for each skill in `skills/` that has a `rules/` folder, which has its relative target, resolves to a directory, and isn't ignored; and no link there dangles;
- the ignore rule, through `git check-ignore`: an installed LID skill is ignored and each own-skill link isn't, and every `!` line names a skill in `skills/`;
- `apm.yml`'s target and its single dependency, and the task wiring in `mise.toml`;
- the LID version gate, on the repo itself and on fixture text for each failure case;
- the hook: outside a cloud session it exits 0 and changes nothing; in a cloud session, with a stub `mise` in a temporary home directory, it prints exactly one JSON object with `reloadSkills` true, and when the stub fails a step, the object's `additionalContext` names that step and the hook exits 0; `MISE_VERSION` equals every mise-action `version:` input; `settings.json` registers it with no matcher; and Renovate's extraction (with the pinned Renovate CLI, as the preset tests run it) reports `MISE_VERSION` and the workflows' `version:` inputs with the same `depName`, datasource and current version.

pytest tests in `tests/test_run_evals.py` cover the `eval` task and the eval models. Most run the eval script in a temporary git repo, with a temporary cache directory and a stub `claude` first on `PATH` that records its working directory, arguments and `TMPDIR` and can create results, wait, end by a signal or exit with a given status. The Renovate tests check that its regex manager reads both settings of this repo's own models file, and run the pinned CLI's lookup on models files that pin older versions, with the datasource pointed at a list in models.dev's shape that the test serves on this machine, so they send nothing to models.dev. One test runs `mise run eval` in this repo itself, to check what mise passes through, with its cache directory and stub `claude` in the test's temporary directory, so it writes nothing in the repo or in the user's cache.

The hook's run in a real cloud session is checked by hand: a cloud session on a branch carrying the hook lists LID's skills at its first turn, `mise run check` passes in it, and a hook run with a broken step shows its notice to the agent.

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Loading the skills developed here | A committed link per skill from `.claude/skills/<name>` and `.agents/skills/<name>` into `skills/` | Linking all of `.claude/skills` to `skills/`; a copy kept in sync by a test; `--plugin-dir` | One copy of the source, editable outside `.claude/`, and committed links load in cloud sessions. A whole-directory link would put installed skills inside the package; a copy can drift; `--plugin-dir` doesn't reach cloud sessions |
| `.agents/skills/` | A real directory with a link per skill | One link from `.agents/skills` to `.claude/skills`; APM's `agent-skills` target | Matches the layout the HLD sets for every repo, so a skill can be for other agents only. The single link would also need no edits per skill. The `agent-skills` target would install a second copy of every skill |
| Where LID is pinned | A root `apm.yml`, which is also the skills package's dependency list | A user-level LID plugin; LID's vendored workflow doc; a separate manifest for this repo's own use | A plugin installed per user doesn't reach cloud sessions or other contributors; the workflow doc carries no `/update-lid` or `/lid-coach`. APM reads the package's dependencies from the root manifest, so one pin serves this repo and every consumer, and a second manifest would be a second LID pin to keep in step |
| What the manifest may list | LID's core plugin only | Further packages, such as LID's arrow-maintenance | Every dependency here installs in every consumer, so a package earns a place only when all of them should have it |
| Ignoring installed skills | `/.claude/skills/*` with a `!` line per own skill | One line per LID skill | A skill a later LID release adds stays ignored without an edit; the `!` lines change only when a skill is added or removed here, which already needs hand-made links |
| LID's skills for other agents | A committed `.agents/skills/` link per LID skill | No links, so only Claude Code sees LID | `AGENTS.md` tells every agent to consult the skill; the links cost one edit when a LID release adds or removes a skill, which the layout test flags |
| Where the version gate runs | A pytest test, run by `check` | A step in the `lid` task | Matches how this repo's other structural checks run, and pyyaml is already a test dependency; the `lid` task stays one `lidc` call |
| The version the gate compares | The lock entry's `version` | Its `resolved_ref` without the `v` | `version` is the package's own declared version, which LID treats as its conventions version; a ref could be a commit |
| How the gate compares versions | By major.minor | The exact version as written | LID treats a patch difference as current, so `/update-lid` leaves the bullet alone on a patch bump. An exact match would fail every patch PR until someone edited the bullet by hand, and would block the automerge the HLD gives patch bumps |
| A bullet newer than the lock only in its patch | The gate passes | Failing, as `/update-lid` stops on any newer bullet | The lock pins the plugin every clone installs, so such a bullet comes only from a hand edit or a reverted pin, and the docs follow the same conventions either way. Failing would bring back an exact comparison in one direction |
| A version without a readable major.minor | The gate fails | Reading it leniently, as `/update-lid` reads `v1.3` | The bullet and the lock are both written by tools; an unreadable one is a mistake to fix, not a form to accept |
| How LID's skills are deployed | Loose, in `.claude/skills/`, by APM below 0.37 | APM 0.37 or later installing LID as a native plugin; APM 0.37 or later with LID's dependency in the object form with `skills: ["*"]`, bumped by a regex manager | Native plugins don't load in worktrees or `claude -p` runs. The object form hides the LID pin from Renovate's apm manager, and a regex manager would bump `apm.yml` without the apm manager's lock-file update |
| Where the APM version cap lives | A package rule in this repo's `.github/renovate.json` | The shared preset | The cap answers this repo's manifest form; each consumer's template owns its own APM pin and the form of its manifest |
| When `check` installs skills | `test` depends on `skills` | A separate dependency of `check` | The tests are the only part of `check` that reads installed skills |
| How the suite runs in parallel | pytest-xdist (MIT), `-n auto` | Splitting the suite across CI jobs (pytest-split); pytest-run-parallel; pytest-parallel | xdist is pytest's process-based runner and helps local runs and CI alike. Separate CI jobs each repeat the mise and uv setup, which costs more than it saves on a suite this size, and give a local run nothing. pytest-run-parallel runs each test in threads to find thread-safety bugs, not to share out a suite; pytest-parallel's last release was in 2021 |
| Where `-n auto` is set | In the `test` task's command | pytest's `addopts` in `pyproject.toml` | In `addopts`, every run of a single file or test would start a worker per CPU first |
| Workers per run | `auto`: one per logical CPU | A fixed count; `auto` with psutil, which counts physical cores | A fixed count would be wrong on machines and runners of other sizes, and `PYTEST_XDIST_AUTO_NUM_WORKERS` covers a container whose quota is below its CPU count. psutil would be another dependency, for a difference not measured |
| How tests are shared out among workers | xdist's default (`load`) | `loadscope` or `loadfile`, which keep a module's tests on one worker; `worksteal` | Measured on the full suite, each mode used the same total CPU (about 170 s) within noise, so none repays a setting of its own |
| Tests slower than about 3 s | No extra tool runs: input a test only starts from, and that the tool then rewrites, is committed with the tests; otherwise left as they are | Merging the Renovate tests' scenarios into fewer Renovate runs; building starting locks once per worker | Past that, a slow test's time is one run of Renovate or `mise lock`, not the test's own work; the Renovate tests already share one resolved config per module in each worker. Merging scenarios would couple tests of separate specs to save a few seconds that run alongside other workers. No two tests start from the same lock, so building one per worker saves nothing |
| Cloud setup | A committed SessionStart hook | The cloud environment's setup script | The hook is reviewed, versioned and updated by Renovate with the repo; a setup script is cached but lives outside the repo |
| Hook sources | No matcher: every source | `startup` only | A resumed or cleared session in a reused container costs about a second, and one that lost its tools gets them back |
| Making installed skills visible | The hook returns `reloadSkills: true` | `/reload-skills` typed at the start of each session; relying on the skills file watcher | Skill discovery runs before the hook finishes, so without a re-scan the first prompt can miss the skills; a manual step would be forgotten |
| Reporting a hook failure | `additionalContext` in the hook's JSON output, exit 0 | A non-zero exit; a plain-text notice on stdout | Only an exit-0 hook's output reaches Claude; a non-zero exit shows the user a notice the agent never sees, and doesn't stop the session either way. Plain text can't share stdout with the `reloadSkills` object, which Claude Code parses as JSON |
| Install order in the hook | `apm`, then skills, then the other tools | One `mise install` first | Skills need only `apm`, so an unrelated tool's failure doesn't cost the session its skills |
| Integrity of the mise download | The release's own `SHASUMS256.txt` | A hash pinned in the hook | Catches a corrupt download without a second value for Renovate to update; it doesn't defend against a compromised release, as a pinned hash would |
| Where evals run | A copy of the plugin's files in a fixed cache directory, refreshed by the `eval` task before each run | Running in the repo root; moving the plugin into a subdirectory (see the prior-art search LLD's Deferred list); scratch and clones kept outside the repo | The runner counts gitignored files toward its 20,000-entry cap, and this repo's working files pass it. A copy fixes that without changing the package layout consumers pin, or giving up the in-repo clones that the sandbox and Grep work with |
| The runs' `TMPDIR` | Always `eval-tmp`, beside the eval copy | Set only when the caller has no `TMPDIR`; a prefix on every documented command | Some systems set `TMPDIR` to a path under `/tmp`, which the sandbox denies, so a caller's value can't be trusted. One fixed place also tells an agent triaging a run where to look. `XDG_CACHE_HOME` still moves it |
| Where the eval models are set | `evals/models.toml`, read by the eval script | Constants in the script; `mise.toml`'s `[env]`; `model:` in each case | A file that holds nothing else gives Renovate one place to edit and a switch a two-line diff. A model set in each case would be one place to change per case |
| How a new model version is noticed | A Renovate PR from a custom datasource over models.dev, never automerged | A check when `mise run eval` starts; a scheduled workflow; [llm-upgrade-bot](https://github.com/agamm/llm-upgrade-bot) or another tool that bumps model IDs; Anthropic's models API as the list | The repo already runs Renovate, and a PR holds the exact change until it's approved. A check at start speaks only to someone already running evals; a workflow would rebuild what Renovate does; a second bot needs its own workflow and permissions for one file. Anthropic's API needs a key. The datasource recipe is [Jamie Tanna's](https://www.jvt.me/posts/2026/11/23/renovate-bedrock-models/) |
| One PR or two for a switch | One, for both models when they move to the same version | A PR for each setting | The usual switch moves both and then needs one new baseline. A developer who wants to move only one edits the PR's branch, and closes the PR Renovate then opens for the other: it proposes a closed version no more |
| Keeping the hook's mise version in step | A regex manager on the same `jdx/mise` dependency, plus a test | The hook parsing the version out of a workflow file; the version in `mise.toml` | One PR per mise release with no parsing of YAML in bash; `mise.toml` holds only a minimum version |

## Open Questions & Future Decisions

### Deferred
1. Whether `CLAUDE_ENV_FILE` survives a resume in the same container. The hook's check for an existing line makes either answer safe.
2. Moving the regex manager into the shared preset, when the template ships a hook of its own.
3. Other platforms for the hook, if cloud sessions ever run on anything but Linux x86-64.
4. Moving to APM 0.37 or later, with LID's dependency in the object form and `skills: ["*"]`, once Renovate's apm manager reads that form.

## References

- HLD: Key Design Decisions on template skills and on LID pin bumps; "The tooling repos' own checks".
- [APM](https://github.com/microsoft/apm) v0.33.0; Claude Code [hooks](https://code.claude.com/docs/en/hooks) (SessionStart output, `reloadSkills` from v2.1.152, `CLAUDE_ENV_FILE`) and [skills](https://code.claude.com/docs/en/skills) (where project skills load, and not in Project threads); [mise releases](https://github.com/jdx/mise/releases).
