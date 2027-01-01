# agentic_development

Shared tooling for repos where coding agents write most of the code: CI workflows and a Renovate
preset that every repo references by version, agent skills that reach repos through the template,
plus the design of the system they belong to.

## Why

Agents write code faster than anyone can review it line by line, so quality has to come from
guardrails that run on every change: strict lint and type checks, tests, and design docs the code
is checked against. Those guardrails only help if every repo has them, and copying setup files
from repo to repo fails in predictable ways:

- **Copies drift.** A repo set up from last month's files misses this month's fixes.
- **Changes need hand edits everywhere,** so most repos never get them.
- **Guardrails erode.** An agent under pressure relaxes a check instead of fixing the code.

The broader aim is to assemble the best existing methods and research for each part of the
lifecycle into one system a single developer can drive, and to build only what's missing.

## What you get

- **One baseline, kept current automatically.** A [copier](https://copier.readthedocs.io)
  template renders the baseline into each repo. When the template, workflow or preset changes,
  [Renovate](https://docs.renovatebot.com) opens an update pull request, which merges by itself
  once CI passes. Raising the bar means changing one repo, not every repo. The exception is a
  new LID minor or major version: its update fails `check` until someone runs LID's
  `/update-lid` on the update's branch, because the design docs need walking to the new
  version. A LID patch release asks nothing of a project, so it merges like any other update.
- **Strict by default, with exceptions you can count.** Checks start as strict as each tool
  allows (for Python, every ruff rule and every ty rule as an error). Each relaxation is a named
  exception that a task lists, so a repo's divergence is visible and can be paid down.
- **CI a repo can't quietly hollow out.** The shared workflow runs every check, even after one
  fails, and fails if a repo has redefined the template's `check` task or any task it depends on.
- **Design that stays connected to code.** Repos follow
  [Linked-Intent Development](https://github.com/jszmajda/lid) (LID): design docs, specs, tests
  and code that cite each other, with a CI gate that fails when the links break.
- **Built from mature open-source parts:** copier, Renovate, mise, GitHub Actions. Nothing is
  tied to one person or organization.

## What's in this repo

| Path | What it is |
|---|---|
| `.github/workflows/check.yml` | The reusable CI workflow. A repo's CI is a stub that calls it with no inputs; it installs the repo's pinned tools with [mise](https://mise.jdx.dev) and runs the repo's `check` task. |
| `.github/workflows/lock-refresh.yml` | A reusable workflow for repos that commit `mise.lock`. On Renovate's template-update PRs it reruns `mise lock` and pushes the result with a GitHub App token, so those PRs pass CI's locked install and still merge automatically. |
| `renovate/default.json` | The Renovate preset: update pull requests merge automatically once CI passes, most new releases wait 3 days first, and template-owned files are left to the template. |
| `skills/prior-art-search/` | An agent skill that searches for existing software, and for published research on approaches, before an agent recommends building something: sources chosen by the need, candidates classified with licenses read from their license files, limitations verified in source, papers tagged by how much was read and linked by name, and a dated note saved for costly choices. The note holds evidence and a verdict: where a cost turns on a choice your own design hasn't made, it records the question for that design rather than working it out, and before saving it checks that its sections agree on each candidate and that its citations match their sources. A tool that fails a requirement only for want of a small addition is kept, and read for where the addition would attach; and before the skill concludes that something must be built, it compares building with extending what it found, naming for each gap whether to wrap, extend, contribute upstream or fork. For that it reads a candidate project's pull requests, issues and contribution guide through its forge (on GitHub, with the `gh` CLI), and it never writes to the project: proposing a change upstream stays your step. When a paper that could change the verdict is readable only as an abstract, it looks for a legal copy (an author's or institution's page, a repository, a preprint) before listing the paper for you to get, and an interactive full search asks you once, before the verdict, for the ones it couldn't find. It uses [ecosyste.ms](https://ecosyste.ms) within that service's free plan, and leaves it out of searches for work or a commercial product unless you or the repo's instructions say that your organisation has an agreement with it. Free keys for some sources (OpenAlex, Semantic Scholar and others) are optional; an OpenAlex key raises the daily budget that its default literature searches spend: copy `skills/prior-art-search/references/settings.example.toml` to `.config/prior-art-sources.toml` in your repo, fill in what you want, and make sure git ignores it (reading it needs Python 3.11 or later). A value you set is sent with every request to its source, and a source that rejects it is skipped for the rest of the run. Before it searches, an interactive run asks about each blank or missing setting that its routes use; writing `false` for a setting declines it, so the run stops asking and names that set-up in one line. PyPI is searched through [pipseek](https://github.com/ohmybahgosh/pipseek)'s published index, downloaded at search time into a gitignored folder and never committed. An optional BigQuery route, for Python needs that filter by classifier, upload date or dependents, needs `gcloud auth application-default login` and a project in the BigQuery sandbox named in `bigquery.project`, and is skipped without them. Every request it sends to the arXiv, OpenAlex and Semantic Scholar APIs (searches, lookups of a paper by ID, open-access checks, citations, related works, recommendations and title lookups) goes through a bundled script, `scripts/harvest.py`, which paces requests across every search on your machine, retries Semantic Scholar's frequent refusals, and keeps raw results out of the agent's context. It needs [uv](https://docs.astral.sh/uv/), which installs a pinned fork of [paper-search-mcp](https://github.com/jmbowman/paper-search-mcp) on first use, and Linux or macOS. It keeps its shared pacing in `~/.cache/prior-art-search/` (under `$XDG_CACHE_HOME` when set). Without uv, the agent sends those requests itself. Where the agent can't search the web or reach a source, you can relay that work by hand to another assistant that can: the agent asks whether you can (or reads it from your instructions), writes a handoff for each round, in the conversation and to a gitignored file, for you to review and pass on, and checks the records you paste back before using them. Its rule file, `rules/trigger.md`, tells an agent when to run it and is meant to load in every session: a repo links `.claude/rules/prior-art-search` to the skill's `rules/` folder. Installing the plugin gives the skill but not that link, and then the agent runs the skill from its description alone, which it does less reliably. It follows the [Agent Skills](https://agentskills.io) format, so it works in Claude Code and other agents. |
| `skills/delivery-loop/` | An agent skill that walks each slice of work through [LID](https://github.com/jszmajda/lid) under a checkpoint cadence the developer chooses: where the session stops for the developer (at every LID design phase, the default; at three checkpoints; or, as experiments for new repos, only at delivery or not at all), with review loops of fresh reviewers and a separate triage agent standing in at the other phases, questions between stops answered with the recommended default and logged for the next stop, a commit message drafted for the developer to commit, and outstanding work kept in the backlog. Its core, five short rule files in `rules/`, is meant to load in every session: a repo links `.claude/rules/delivery-loop` to that folder, and overrides one rule by listing its file in `claudeMdExcludes` and stating its own form. Installing the plugin gives the skill but not that link, so the core doesn't load; how a repo not rendered from the template sets it up is still to be decided. The rest is step references read at the step that needs them. It needs LID's skill. Rules that name a backlog, the task tracker, a review log or `mise run check` apply where the repo has them. A committed link checks out as a text file on Windows unless git's `core.symlinks` is on, and then the core doesn't load. The template doesn't deliver it yet. |
| `skills/session-wrap-up/` | An agent skill that closes out a session: it proposes a home for each durable lesson, following the repo's own rules for where knowledge lives, lists the session's loose ends after checking them against the current state, proposes recording the ones that name work as tasks in the repo's backlog, drafts feedback for other repos as outbox drafts in that backlog for the developer to deliver, and ends with a prompt that starts the next session. It writes nothing the developer hasn't chosen, apart from the commit-message draft where the repo has agents keep one, shows the exact text first of any chosen item whose writes a diff of the repo won't show, and a non-interactive run only reports. In a linked worktree it sorts what the session left in the scratch folder and proposes moving what is worth keeping to the main checkout before the worktree is deleted. After a context compaction it searches the session transcript, but only at a location the harness or the developer states; without one, it says which turns it didn't review. It triages the agent's memory at a directory the harness or the developer states: each entry is kept, moved into the repo, merged or retired, and each change is shown in full and confirmed before it is written (Claude Code may ask permission for the reads and writes there). It triages the process notes the hooks below collect from subagents, which it reads from the session's notes directory beside the transcript, outside the repo (Claude Code may ask permission for that read), and says when subagents ran without the hooks. Recording tasks needs a `backlog/` in Backlog.md's format, its `backlog` CLI on `PATH`, and backlog settings with `remote_operations: false` and `auto_commit` off, since otherwise the CLI fetches or commits; without them, loose ends stay a list in the report. Work that a repo can't hold publicly goes to a private outbox, which can be a write outside the repo (to a private repo named in `~/.config/task-tracker/config.yml`), and Claude Code may ask permission for it. |
| `hooks/hooks.json`, `skills/session-wrap-up/hooks/` | Claude Code hooks, shipped with the plugin and registered in this repo's `.claude/settings.json`, that ask each finished subagent one fixed question about the friction it met and save the notes from its reply (the part between `<notes>` tags, or the whole reply, flagged, when it has none) as a notes file beside the session transcript, without changing the subagent's report. Each subagent costs a short housekeeping turn and, outside auto mode, a permission prompt; they ask only in interactive sessions, and `SUBAGENT_NOTES=off` turns them off. They need `python3` 3.11 or later. A repo that installs this package from its own root `apm.yml` gets them from `apm install`, which adds them to its `.claude/settings.json` and puts the script under `.claude/hooks/`. A repo that gets the skills through a template doesn't get them, and a cloud session doesn't install plugins: for those, [the skill's reference](skills/session-wrap-up/references/subagent-notes-hooks.md) gives the settings to add by hand. |
| `.claude-plugin/` | Packages this repo as a Claude Code plugin (the repo root is the plugin), with a one-plugin marketplace, so Claude Code can install it straight from this repo. |
| `apm.yml`, `apm.lock.yaml`, `.claude/hooks/` | [LID](https://github.com/jszmajda/lid)'s skills pinned with [APM](https://github.com/microsoft/apm). The pin serves this repo and, as the skills package's dependency, every repo that installs the package. Also this repo's hook that installs the tools and skills in Claude Code cloud sessions. |
| `evals/` | Behavior evals for each skill, in `evals/<skill>/`, run by hand with `mise run eval`, which runs `claude plugin eval` in a clean copy of the plugin; each skill's `latest-results.md` gives every case's most recent triaged result. `evals/decision-records/` is an experiment that tests no skill: whether a recorded decision changes what an agent does. See its README. |
| `scripts/` | The workflow's helper script, fetched at the workflow's own commit; `run_evals.py`, which the `eval` task runs; and `collect_scenarios.py`, with which `check` imports the interactive scenarios (still to come) without running them. |
| `skills/task-tracker/` | An agent skill for a repo's task backlog: outstanding work as one Markdown file per task in [Backlog.md](https://github.com/MrLesk/Backlog.md)'s format with a few extra keys, a read-only tool (`scripts/tasks.py`) that lints the files and ranks what is ready, separately for the developer and for agents, and the rules agents follow to record, pick up and finish tasks and to draft work for other repos. It assumes the repo already has a backlog: a `backlog/config.yml` with the statuses and task types the skill's format reference lists. The tool needs [uv](https://docs.astral.sh/uv/) and Python 3.11 or later, which uv can provide. It has no other dependencies: its YAML parser, [oneyaml](https://github.com/recursive-ai-oss/oneyaml-python), is vendored in `scripts/_vendor/`, so it needs no package index. Agents create tasks with Backlog.md's `backlog` CLI, and blockers on GitHub are looked up with the `gh` CLI. Blockers in other trackers, such as Jira, are designed but not built yet: a repo declares a reference scheme for each tracker, and each machine names a command that answers for it, or an agent reads the tracker through its own tools and records what it read. Still in progress: its lint and ranking are being rebuilt to their specs, and the template doesn't deliver it yet. |
| `tools/parallel-sessions/` | Machine-level setup for trialling [Orca](https://github.com/stablyai/orca) to run several agent sessions at once, on Linux (x86_64 or arm64) only: a launcher that keeps Orca's usage reporting off, an installer that checks a downloaded package against its GitHub release before installing it, a settings check that reports Orca settings, installed files and Claude Code hook entries that differ from the expected state, and a setup script that shows, then applies, the launcher, its menu entry and a [Clash](https://github.com/clash-sh/clash) hook in `~/.claude/settings.json` that warns before two worktrees edit the same file. The scripts need [uv](https://docs.astral.sh/uv/), and setup needs `git` and `claude` too; Clash is optional. They aren't shipped to other repos. See [the Orca guide](docs/wiki/orca.md). |
| `tools/lld-probes/` | Two prompts this repo's own [LID](https://github.com/jszmajda/lid) walks give to a fresh subagent: an edge-case probe that traces every branch and boundary of one low-level design and lists the paths it doesn't handle, and a check that each recorded design decision is reflected in a spec. They are used here through a rule in `AGENTS.md` and aren't part of the plugin; see [their design](docs/intent/lld-probes/lld-probes-design.md). |
| `backlog/` | This repo's own backlog, tracked with the skill above; see [its README](backlog/README.md). |
| `docs/` | The system's high-level design and its decision records, each component's design and specs, prior-art notes, a log of each review wave's yield and cost, lessons about the development process, and the pre-registered trials of changes to the process and the skills (`docs/trials/`, run as [this guide](docs/wiki/pre-registered-trials.md) describes). `docs/wiki/` holds guides and reference pages kept apart from design docs and prior-art notes, starting with [Orca](docs/wiki/orca.md), which is being trialled for running several agent sessions at once, and [mdBook with Pagefind search](docs/wiki/mdbook-pagefind.md) and [a custom link preprocessor](docs/wiki/mdbook-graph-preprocessor.md), the spikes behind the planned docs site. The site's design, with the `type` and `description` every `docs/` page is to carry and the `mdbook-wayfinding` preprocessor's views, is the [knowledge-base design](docs/intent/knowledge-base/knowledge-base-design.md); none of it is built yet. It also holds [success stories](docs/wiki/success-stories/README.md): profiles of ten projects that develop quickly with coding agents without losing quality, and the practices they share. |

## Using it

Most repos get everything through a template rather than from this repo directly. The first is
[copier-python](https://github.com/jmbowman/copier-python), a strict Python baseline. Its README
covers onboarding a new or existing repo.

To use the skills before the template delivers them, install this repo as a Claude Code plugin:

```
/plugin marketplace add jmbowman/agentic_development
/plugin install agentic-development@agentic-development
```

This tracks the default branch, not a release tag. In other agents, copy or link
each skill's directory in `skills/` into the agent's skills directory (commonly `.agents/skills/`).

In this repo itself, each skill in `skills/` is linked from `.claude/skills/` (for Claude Code)
and from `.agents/skills/` (for other agents). `.claude/rules/` links the always-loaded rules two
of them ship, the `delivery-loop` skill's core and the prior-art search's rule on when to run it,
so this repo runs on the process it ships.

## Status

Early: one template (Python), GitHub only, Linux runners. Two shared agent skills are built:
prior-art search, and session wrap-up, which triages agent memory and whose fast checks after applying items are still to come. It reads the process notes that its hooks collect from subagents, and records loose ends as tasks.
The template delivers skills to a repo, installed from a lock file (copier-python v0.3.0 and
later): for now, prior-art search and LID's. Session wrap-up, the task tracker and `delivery-loop`
are in this repo's releases from v0.4.0, and the template doesn't link them yet. A third skill,
the task tracker, is in progress: its rules and tool are usable in this repo, whose backlog it tracks. A fourth, `delivery-loop`, carries the
process (checkpoint cadences, review loops, commit drafting) as rule files every session loads
and step references ([design](docs/intent/delivery-process/delivery-loop/delivery-loop-design.md));
this repo runs on it, and its step triggers have evals in `evals/delivery-loop/`. The template doesn't
deliver it yet. Commit gates and the review ledger are designed in outline only
([design](docs/intent/delivery-process/delivery-process-design.md)).

## Developing this repo

Install [mise](https://mise.jdx.dev), then run `mise trust` and `mise run setup`. Setup also
installs the LID skills that `apm.lock.yaml` pins and links them for other agents (skills and links
are gitignored, so a fresh clone has none until then); run `mise run skills` again after a LID update. `mise run check` runs everything CI
runs, and needs network access to GitHub the first time it installs the skills. Its tests run in
parallel, one worker per CPU; `mise run test -- -n 0` runs them one at a time. Start with
[`docs/high-level-design.md`](docs/high-level-design.md) for the design.

In a Claude Code cloud session, a SessionStart hook installs mise, the pinned tools and the
skills before the first prompt. The environment's network policy must allow GitHub (releases
and git), `nodejs.org`, npm and PyPI. Threads in a claude.ai Project don't run the hook or load
the repo's skills.

## License

[Apache License 2.0](LICENSE).
