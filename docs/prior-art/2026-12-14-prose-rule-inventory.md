# Inventory: prose agent rules and what could check them (2026-12-14)

- **Task:** AD-412, acceptance criterion 1. The search for mechanisms is [its companion note](2026-12-14-prose-rule-enforcement.md).
- **Used by:** AD-478 (which rules leave `AGENTS.md` as checks rather than move), AD-215 (which hooks the gates-and-hooks leaf carries).

## Scope

The rules agents must follow that live only as prose, in:
- `AGENTS.md` (its working rules and the LID sections);
- [`docs/process-lessons.md`](../process-lessons.md);
- the "What it obligates" lists of the decisions in [`docs/decisions/`](../decisions/), where an obligation is a rule for agents;
- the action rules in this repo's own skills (`skills/task-tracker`, `skills/session-wrap-up`, `skills/prior-art-search`). Rules about a skill's report format belong to AD-400, which searches for ways to make agents follow skill instructions; the installed LID skill is upstream's and isn't covered.

Rules that a developer keeps in their own user-level instructions are restated generically, as the task asks. One row covers one rule as a unit of behaviour, not each sentence that states it. A process lesson that is advice for a person designing or reviewing (how to size an eval scaffold, say) isn't a rule an agent follows at a known moment, and is listed only where some part of it is.

## Kinds of check

The kinds run from strongest to weakest. A rule can take more than one: a cheap early check that gives feedback in the session, and a stronger one behind it.

| Kind | What it is | Where it holds |
|---|---|---|
| **Confine** | The action is refused whatever form the command takes: the sandbox, with the unsandboxed retry turned off (strict sandbox mode), limits what shell commands read, write and reach; permission rules on paths (`Read`, `Edit`) limit Claude Code's built-in file tools. Each covers only its own tools, so a path needs both. A Bash command-pattern deny isn't Confine: it matches the command text only, so it counts as a Hook | Repo-level permission rules hold wherever the repo's settings load: local sessions, and single-repository cloud sessions started on the repo; not a claude.ai Project thread or a multi-repository cloud session (`docs/decisions/process-component.md:124-128`), and not where a work environment forbids repo settings. Managed and user-tier settings, and the sandbox, hold only on machines that install them ([settings-tiers decision](../decisions/settings-tiers.md)) |
| **Hook** | A deterministic hook on the tool call blocks, rewrites or warns about it (Claude Code's `PreToolUse`), or checks a condition when the agent stops (`Stop`); a Bash command-pattern permission deny has the same strength | Repo-level hooks hold as repo-level permission rules do, single-repository cloud sessions started on the repo included, but not where a work environment forbids repo hooks; hooks in managed or user settings hold only on machines that install them. Commands can reach the same effect another way (a heredoc instead of the edit tool, `git -C . push` instead of `git push`), so a hook rule catches the usual path, not every path |
| **Result** | A deterministic check of what the change leaves behind, at commit time (prek) and in CI | Every session, cloud included: CI runs whatever made the change. It sees only what leaves a trace in the tree |
| **Judge** | A model judges the action or its output against the written rule during the session, as [Probity](https://github.com/nizos/probity) does | In-session only. The developer has ruled that nothing in CI depends on a model judge |
| **Tool** | A command does the procedure, so no prose rule is left to follow (a script that builds a brief, a task that checks the staged tree) | Wherever the command runs; the rule becomes "use the command" |
| **None** | Judgment the process relies on. Review waves, triage and the developer's checkpoints catch misses | — |

A Stop hook that checks process state (whether the checks ran, a decision log's shape, a wave folder's files, a probe report's rulings) gives feedback and doesn't block, since the [enforcement decision](../decisions/enforcement-model.md) obligates in-session hooks that give feedback without blocking phase transitions and forecloses blocking ones that track phase state; only a Result check, at prek and in CI, gates. Rows mark such a check **Hook (Stop, advisory)**.

"Today" names the check that already enforces a rule, wholly or in part, or "—".

## Commits and git state

| # | Rule | Source | Check that could enforce it | Today |
|---|---|---|---|---|
| 1 | Agents don't commit, push or run any git command that changes the index, moves a branch or rewrites the working tree | `AGENTS.md` Commits; developer's user-level instructions | **Hook** on Bash git commands (a `PreToolUse` hook, or permission denies on the command forms); **Confine** by a sandbox write deny, with `Edit` denies for the file tools, on the index, `HEAD` and the branch refs (`.git/index`, `.git/HEAD`, `.git/refs/heads/**`; in a linked worktree the index and `HEAD` sit under the main checkout's `.git/worktrees/<name>/`), which has to leave `git fetch` its writes to `.git/objects/`, `.git/refs/remotes/`, the remote-tracking reflogs under `.git/logs/refs/remotes/`, `packed-refs` where a fetch prunes a packed ref, and `FETCH_HEAD` (`.git/FETCH_HEAD`, or the worktree's own `.git/worktrees/<name>/FETCH_HEAD` in a linked worktree) | a user-level hook outside this repo (not in the repo, so not on other developers' machines) |
| 2 | The commit message is drafted in `commit-message.md`: a summary line, a blank line, then the body | user-level instructions; `AGENTS.md` Commits | **Result**: a commit-msg lint at prek's `commit-msg` stage (AD-171 trials one), since the draft becomes the commit message through `git commit -F`; a CI lint of the PR's commits would back it where prek isn't installed, and no task builds one yet; **Hook (Stop, advisory)**: a lint of the draft's shape, for feedback in the session | — |
| 3 | Don't replace a draft that hasn't been committed (compare its summary with `git log -1`) | `AGENTS.md` Commits | **Hook** on writes to `commit-message.md`, which needs state the file doesn't hold, since the session that wrote a draft must still redraft it (after each wave's fixes, and at the delivery checkpoint): the hook records which session wrote the draft (a sidecar file in protected state, for example) and refuses only a write by a different session while the draft's summary line differs from `git log -1`; without that state, advisory | — |
| 4 | One commit per slice that has cleared tests and its review loop | `AGENTS.md` Commits | **Result**, in part: the slice's review-log rows exist, *Checkpoint* row included; whether the loop really stopped is **None** | — |
| 5 | Never stage supplied papers in `inbox/` | `AGENTS.md` Supplied papers | **Result**: no tracked path under `inbox/` | `.gitignore` (prevents a plain `git add`, doesn't check: `git add -f` passes) |

## Checks and hand-back

| # | Rule | Source | Check that could enforce it | Today |
|---|---|---|---|---|
| 6 | Run `mise run check` with no virtualenv active before handing back a change | `AGENTS.md` Running the checks | **Hook (Stop, advisory)**: has the command run, from the transcript, since the last write (Probity's `requireCommand` pattern); CI repeats it as **Result** | CI runs `mise run check` |
| 7 | To check exactly what's staged, extract the staged tree and run the checks there | `AGENTS.md` Checking the staged tree | **Tool**: a `mise` task that builds the copy and runs the checks, knowing the two tests that fail there | — |
| 8 | Re-read `README.md` against the change and fix what it made false | `AGENTS.md` README | **Result** for paths (listed and linked paths exist); **Judge** or review for the rest | `test_readme.py` (paths) |
| 9 | After adding or changing a task, run `mise run tasks -- check` | `AGENTS.md` Tasks; task-tracker skill | **Result** | `test_the_repo_backlog_passes_its_own_check` in CI |
| 10 | An open or deferred spec needs a task that cites its ID | `AGENTS.md` Tasks | **Result**: every `[ ]` and `[D]` spec ID appears in an open task's text (a range in prose needs a parser that reads ranges) | — |
| 11 | When a tenet is added, removed or reordered, update the tenet citations | `AGENTS.md` Tenet citations | **Result**: each "tenet N" cited exists, and its quoted name matches the HLD's | — |
| 12 | Annotate the entry point of a behaviour with `@spec`; no orphan IDs | `AGENTS.md` LID | **Result** | `mise run lid` (reverse-orphan, coverage, ID format) |
| 13 | When a spec's text changes, check that the code still satisfies it and reopen the marker if not | `AGENTS.md` Spec markers | **Result** flags each changed spec line still marked `[x]` for the review brief; the verdict is **None** | — |

## Checkpoints, decision log and review loops

| # | Rule | Source | Check that could enforce it | Today |
|---|---|---|---|---|
| 14 | Stop at once for an action that is hard to undo or reaches outside the repo (a push, a message, another repo, machine config) | `AGENTS.md` Checkpoints | **Hook** for the actions a command names: push (a hook or command-pattern denies), and `gh` write verbs and `SendMessage` to a target that isn't one of the session's own agents (a permission `ask` rule or a hook's ask decision, so the developer approves each, as filing an approved draft and delivering a request to another repo's session need; messages to its own subagents are sanctioned, to continue one and for the session-wrap-up skill's fixed question); **Confine** for writes outside the repo root, scoped as row 41; **None** for "hard to undo" in general | the user-level git hook (push) |
| 15 | Ask at intake in one round; stop at up to three checkpoints; don't wait between them | `AGENTS.md` Checkpoints; [checkpoint decision](../decisions/checkpoint-cadence.md) | **None**: when to stop is judgment. The checkpoint decision's review-log counts (the *Checkpoint* rows) show the cadence afterwards | — |
| 16 | Each default taken is a numbered row in `tmp/review-waves/<component>/decisions.md`; a held checkpoint adds a line naming the rows it showed | `AGENTS.md` Checkpoints | **Hook (Stop, advisory)**: a deterministic check of the log's shape (numbered rows, columns, a line after each checkpoint), in the session since `tmp/` is gitignored; whether every default was logged is **None** | — (the checkpoint decision names this as a prose rule with no check behind it) |
| 17 | Every slice, spec change and prior-art note is reviewed in waves until triage accepts nothing | `AGENTS.md` Review waves; [review-wave decision](../decisions/review-wave-stopping.md) | **Result**, in part: a committed slice has review-log rows for its waves; the wave limit (escalate before a sixth) is derivable from the slice's review-log rows. The review-log rows themselves are written by hand | — |
| 18 | Snapshot the changed files into `wave-<n>/` before each wave, with `triage.md` and a note of what the fixes changed | `AGENTS.md` Review waves step 1 | **Tool**: a command that takes the snapshot; **Hook (Stop, advisory)**: each wave folder holds its snapshot, `triage.md` and the note of what the fixes changed | — |
| 19 | Reviewers are fresh subagents, never resumed; triage is a separate agent | `AGENTS.md` Review waves steps 2-3 | **Hook**, advisory: warn on `SendMessage` to an agent that ran a review brief; **None** otherwise | — |
| 20 | A review brief carries the intended uses, the rejected and deferred findings, the decision log's path, the revision under review, absolute paths, and the lens-specific asks | `AGENTS.md` Review waves step 2; Subagents | **Tool**: a brief builder that fills the fixed parts; **Judge** on the `Agent` call's prompt for the rest | — |
| 21 | Never use the built-in Explore or Plan agents for implementation or review work | `AGENTS.md` Subagents | **Hook**, advisory: warn on an `Agent` call with those types (the hook can't tell the work's purpose) | — |
| 22 | A brief that needs output on disk names a file the harness allows (`review-<lens>.md`, not `findings-…`, `report-…`, `summary-…`, `analysis-…`) | `AGENTS.md` Subagents | **Hook** on the `Agent` call's prompt: a deterministic pattern match on the path the brief names as its required output only, since a match anywhere in the prompt would also refuse a brief that quotes this rule; advisory where the hook finds no such path | — |
| 23 | A spec-review fix that changes no meaning is applied only past the acceptance bar; a choice between readings is a fork | `AGENTS.md` Spec-review findings | **None** | — |
| 24 | A brief for a skill run keeps the skill's own limits and evidence rules | `AGENTS.md` Skill limits in briefs | **Judge** on the `Agent` call against the skill's text | — |
| 25 | Add a review-log row after each wave, eval run or scenarios run; never add rows to the frozen history file | `AGENTS.md` Review log | **Hook** or **Confine** refusing writes to the history file, and **Result**: the history file matches its committed hash; that a wave got its row is **Hook (Stop, advisory)**, from the wave folders | — |
| 26 | A scenario passes only when it passed in three runs of the same skill text; update `latest-results.md` with each eval row | `AGENTS.md` Review log | **Result**: the scenario row's run count, and the results file's rows agree with the log | — |
| 58 | The author creates the tasks for deferred findings, each carrying triage's fix in full; applying a fork's reading updates every record of the ruling; each accepted fix is carried to every other place that restates the fact it changed | `AGENTS.md` Review waves step 4; `process-lessons.md` | **Hook (Stop, advisory)**, in part: each "backlog" ruling in a wave's `triage.md` names a task that exists (in the session, since `tmp/` is gitignored); **None** for the rest | — |
| 59 | A triage brief quotes the review-wave decision's definition of *accepted* word for word | `AGENTS.md` Review waves step 3 | **Hook**, advisory, on the `Agent` call's prompt, selected by a brief whose required output is `wave-<n>/triage.md` (without a selector it would fire on every reviewer, probe and search brief): the prompt contains the exact text (deterministic) | — |
| 60 | Each delivery checkpoint leaves a *Checkpoint* row in the review log, with the defaults taken, the number overturned at each checkpoint and the other stops | `AGENTS.md` Checkpoints; [checkpoint decision](../decisions/checkpoint-cadence.md) | **Result**: a committed slice has a *Checkpoint* row with those columns filled | — |
| 87 | When a script leaves a skill's `manual.md`, its dated result lines move to the review log as rows in the same change | `AGENTS.md` Review log | **Result**: a change that removes dated result lines from an `evals/<skill>/manual.md` adds review-log rows carrying them (the files keep the dated lines of scenarios still run by hand) | — |

## LLD probes

| # | Rule | Source | Check that could enforce it | Today |
|---|---|---|---|---|
| 27 | Run the edge-case probe after drafting or revising a leaf LLD, and the coverage check after drafting specs, before the next phase | `AGENTS.md` LLD probes | **Result**, in part: a change that edits an LLD's mechanisms has a *Probe* review-log row for that LLD; **Hook (Stop, advisory)**: the probe report is present, in the session since `tmp/` is gitignored; whether the revision was substantial is **None** | — |
| 28 | A probe brief holds only the prompt sentence, the labelled paths and the changed headings | `AGENTS.md` LLD probes 1-2 | **Tool**: a brief builder (the row numbers it needs are already computed by command) | — |
| 29 | Each report gets a dated first line, a ruling under each finding, and a review-log row; a second dispatch writes to `<n>b` | `AGENTS.md` LLD probes 4-6 | **Hook (Stop, advisory)**: a check of the report's structure (a dated first line, a ruling under each finding), in the session since `tmp/` is gitignored; the review-log row is **Result** | — |
| 61 | Add a decision-log row for each probe ruling that chose between options the developer could reasonably have taken differently, and for no other | `AGENTS.md` LLD probes 5 | **None** | — |

## Content placement and public content

| # | Rule | Source | Check that could enforce it | Today |
|---|---|---|---|---|
| 30 | Outstanding work goes in a task, not only in an issue, a note or a wrap-up | `AGENTS.md` Tasks | **None**; **Judge** at most | — |
| 31 | Agents never edit `backlog/focus.yml` | `AGENTS.md` Tasks; task-tracker skill | **Confine** by an `Edit` deny on the file (file tools) and a sandbox write deny (shell); **Hook** as a fallback | — |
| 32 | Guides go in `docs/wiki/`, intent in the arrow, lessons in `process-lessons.md`, tool bugs in `docs/tool-feedback/` | `AGENTS.md` Knowledge base | **None** | — |
| 33 | A tool-feedback entry first checks the tool's docs and records whether the behaviour is intended; run outputs are saved beside it | `AGENTS.md` Tool feedback | **None** | — |
| 34 | A security problem found in a tool goes to the developer, never into a tracked file | `AGENTS.md` Tool feedback | **Judge** on writes to tracked docs; **None** otherwise | — |
| 35 | Don't reference private repositories or personal details in tracked files | `AGENTS.md` Public content only | **Result**: a scanner with a denylist kept outside the repo (a list in the repo would itself publish the names), run at prek on machines that hold the list, and in CI only if the list is supplied as a secret; **Judge** for what no list names | — |
| 36 | Docs carry current intent, written to be read cold: no narration of how they changed | `AGENTS.md` LID | **Judge** on writes to `docs/intent/` and the HLD; review waves catch misses | — |
| 37 | Before saving to agent memory, test whether it is project intent that belongs in the arrow | `AGENTS.md` LID | **Judge** on writes to the memory directory | — |
| 38 | All changes walk the arrow; bugs get no short-circuit | `AGENTS.md` LID | **None** (a phase gate is ruled out by the [enforcement decision](../decisions/enforcement-model.md)); results checked by rows 12, 13 and the test properties (row 44) | `mise run lid` |
| 62 | Before a prior-art search, spec only what agents must do today, and leave behaviour a candidate tool would decide as open questions | `AGENTS.md` Specs before a prior-art search | **None**; **Judge** at most | — |
| 63 | To find the design behind a file, look up its `@spec` lines, then the HLD's Components table, then the design docs, in that order | `AGENTS.md` Which segment owns a file | **Tool**: a command that prints the owning segment | — |
| 64 | A question the developer can answer in the session is asked there; it becomes a `decision` task only if still open when the session ends | `AGENTS.md` Tasks | **None** | — |
| 65 | Tool feedback gets one drafting task and one filing task per tool, not one per entry | `AGENTS.md` Tasks | **Result**: no tool-feedback file has more than one open drafting task | — |
| 66 | A task links the GitHub issue it came from, and the issue is closed when its tasks are done | `AGENTS.md` Tasks | **Result**, needing the forge: a Done task's linked issue is closed when no open task links it | — |
| 88 | A wiki page whose instructions depend on the operating system or architecture says which platforms they were tried on, and keeps each platform's notes apart | `AGENTS.md` Knowledge base | **None**; **Judge** on writes to `docs/wiki/` at most | — |

## Commands and the environment

| # | Rule | Source | Check that could enforce it | Today |
|---|---|---|---|---|
| 39 | Edit files with the edit tool, not shell heredocs, `sed -i` or scripts | user-level instructions | **Hook** on Bash commands that write files (redirects, heredocs, `sed -i`, `tee`, interpreter one-liners) whose target is in the repo and not gitignored (tracked or new), nor in the scratchpad (the tool-feedback rule saves each run's output to `tmp/` as it runs, often through `tee`); it catches the usual forms, not every one | — |
| 40 | Read only the project, sibling project repos and the agent's own config; not personal folders | user-level instructions | **Confine**: sandbox read denies (shell) **and** `Read` permission denies (file tools) on those paths | — |
| 41 | Don't edit another repo from this session; send the request to a session there | user-level instructions | **Confine**: the sandbox's write scope (shell) and `permissions.blockWritesOutsideWorkingDirectories` or `Edit` denies (file tools), with the main checkout's `backlog/private/outbox/` (where a worktree session writes private outbox drafts), the session's temp folder, the agent memory directory the harness names and, in a linked worktree, the main checkout's git directory where sanctioned git commands write (`.git/objects/`, `.git/refs/remotes/`, `.git/logs/refs/remotes/`, `packed-refs` when pruning, and the worktree's own `.git/worktrees/<name>/FETCH_HEAD` for `git fetch`, as row 1 scopes them, and `.git/objects/` for `git write-tree`), and the cache and install directories that the repo's checks and sanctioned installs write (uv's, mise's and prek's, under the home directory) allowed; whether Claude Code's sandbox already allows a worktree's common git directory or these caches is unread (docs only); **Hook** on writes outside the project root, with the same exceptions | — |
| 42 | From a scratch copy, call pinned tools by absolute path, not `mise -C <repo>`; unset `TY_CONFIG_FILE` there | `AGENTS.md` Scratch runs | **Hook**, advisory, on `mise -C` | — |
| 43 | Avoid shell-search pitfalls: large bounded repeats in `grep -o`, patterns starting with `-`, files with a NUL byte (`grep -a`) | user-level instructions; `process-lessons.md` Research | **Hook**, advisory, on the pattern shapes that fail silently; **Tool** (a search wrapper) | — |
| 44 | Tests that cite an EARS ID fail on the base tree and pass on the change; the green survives a source-only re-run; the implementer doesn't edit tests | [test-first decision](../decisions/test-first.md) | **Result** (the planned property checks) | — (obligated, not built) |
| 45 | Python tests use pytest style, not unittest | user-level instructions | **Result** | `ruff` with `ALL` selected (its PT rules flag unittest-style assertions) |
| 46 | A test that runs a script asserts its exit status, fails on a traceback, and runs with `cwd` in the temporary directory; a script meant to use only the standard library runs on the interpreter the venv was made from (`sys._base_executable`) | `AGENTS.md` Script tests | **Result**: a static check of `subprocess` calls in tests | — |
| 47 | A script's exit status 1 means one thing: `main` catches anything unexpected and exits 2 | `process-lessons.md` | **Result**: a static check that each script's `main` has the catch-all | — |
| 48 | When a Clash prompt's result names a conflict, keep edits to that file small and name it at the checkpoint | `AGENTS.md` Clash prompts | **None** | — |
| 49 | Draft outward-facing text inline for review before filing it | user-level instructions | **Hook**, advisory: `gh issue create` or `gh pr create` asks the developer | — |
| 67 | In the test-first variant, each parallel agent runs where it can't read the other's output | [test-first decision](../decisions/test-first.md) | **Hook**: a `PreToolUse` hook keyed on `agent_type` denies the file tools and Bash reads of the other agent's output path (it catches the usual path; subagents share the session's sandbox and permission rules, so shell reads stay open); **Confine** only where each agent runs as its own session or `claude -p` process with its own settings and sandbox (its own worktree) | — (obligated, not built) |
| 68 | Briefs that withhold text from an agent come from a prompt builder whose leak check refuses a brief in which withheld text survives | [test-first decision](../decisions/test-first.md) | **Tool**: the leak-checked prompt builder | — (obligated, not built) |

## Own skills' action rules

| # | Rule | Source | Check that could enforce it | Today |
|---|---|---|---|---|
| 50 | Never choose a task ID by hand; create tasks with the CLI | task-tracker | **Hook** on the Write tool creating a new file under `backlog/tasks/` (not a rename, which the duplicate-ID steps make) | — |
| 51 | Never set `Draft`, `task demote`, `task edit -t`, `doctor --fix`, `board export`, `agents --update-instructions` | task-tracker | **Hook**: permission denies on those command forms, or a hook (both match the command text, so they catch the usual form) | — |
| 52 | Never edit or remove an existing `sessions` record | task-tracker | **Result**: a task's existing `sessions` entries are unchanged against the base commit | — |
| 53 | Tick an acceptance criterion only on evidence | task-tracker | **None** | — |
| 54 | Write nothing until the developer has seen and confirmed the exact text | session-wrap-up | **None** (the approval gate is the skill's own) | — |
| 55 | Never install or run a candidate; never write to a candidate's project | prior-art-search | **Hook** on installs whose source is a candidate's clone path or URL (`pip install git+…`, `npm i <path>`, a build under `tmp/prior-art-search/`), not the repo's own `mise install`, `uv sync` or `apm install`, and an ask on `gh` write verbs against other repos (row 14's ask: the developer approves each, as with an upstream contribution the note recommends); **Confine** by network limits where a sandbox applies | — |
| 56 | Never read the access-settings file with a file-read tool or `cat` | prior-art-search | **Confine** by a `Read` deny on that path, meant to leave the skill's `python3 -I -c` read and the harvester's own read working. Open for AD-215: Claude Code merges paths from permission rules into the sandbox's configuration, so with the sandbox on the deny may also block those sanctioned reads (docs only; the sandbox baseline's fixtures settle it) | — |
| 57 | Keep each service within its rate limit | prior-art-search | **Tool**: the harvester paces its services | harvester (arXiv, OpenAlex, Semantic Scholar) |
| 69 | Never add `onStatusChange` to a task or the backlog config | task-tracker | **Result** | `tasks check` (CI) |
| 70 | Finish a parent task only when all of its subtasks are Done | task-tracker | **Result** | `tasks check` (CI) |
| 71 | A ruling only the developer can make is a `decision` task, with `performer: human` | task-tracker | **Result** for the performer of a `decision` task; whether a task should be a decision is **None** | `tasks check` (CI), performer part |
| 72 | Don't rename a task's file by hand; the duplicate-ID steps are the only rename | task-tracker | **Result**, in part: a file name that doesn't start with its task's ID | `tasks check` (CI), in part |
| 73 | Never change a `priority` whose `priority_set_by` is `human` | task-tracker | **Result**: such a priority is unchanged against the base commit | — |
| 74 | Never change a milestone's `## Importance` section | task-tracker | **Result**: the section is unchanged against the base commit | — |
| 75 | Leave `assignee` empty | task-tracker | **Result**: a lint of new or changed tasks' `assignee` | — |
| 76 | Deleting a task (`task delete`) is the developer's call | task-tracker | **Hook** on the command | — |
| 77 | In a repo with no backlog directory, don't create one or run `backlog init` | task-tracker | **Hook** on the command | — |
| 78 | Search the backlog before creating a task | task-tracker | **None** | — |
| 79 | Never put an access setting's value in a prompt, record, note, the conversation or the literal text of a command | prior-art-search | **Hook** on Bash commands and `Agent` prompts that contain a value from the settings file (the hook can read the file); **Result**: a secret scan of tracked files | — |
| 80 | Send a request that carries a key as a shell command, never with the fetch tool | prior-art-search | **Hook** on `WebFetch` to the hosts of services whose setting has a value (the hook can read the settings file) | — |
| 81 | Send every arXiv, OpenAlex and Semantic Scholar API request through the harvester | prior-art-search | **Hook** on `WebFetch` and `curl` to `export.arxiv.org`, `api.openalex.org` and `api.semanticscholar.org` | — |
| 82 | Never stage or commit the access-settings file | prior-art-search | **Result**: the file isn't tracked | `.gitignore` (prevents a plain `git add`, doesn't check) |
| 83 | Never use a shadow library | prior-art-search | **Confine** by network domain denies on the libraries a list names (the sandbox's for shell commands, `WebFetch` rules for the fetch tool) | — |
| 84 | Search queries never carry private content | prior-art-search | **Judge** on `WebSearch` calls (row 35 covers tracked files) | — |
| 85 | Read agent memory and transcripts only at a location the harness or the developer states; never work out a path | session-wrap-up | **None** (a hook can't tell what was stated) | — |
| 86 | A non-interactive run writes no file anywhere | session-wrap-up | **None** | — |

## What the inventory shows

- **Many rules are judgment, and stay prose.** About a fifth of the 88 rows (16 whole rows: 15, 23, 30, 32-33, 38, 48, 53-54, 61-62, 64, 78, 85-86, 88; and the verdict parts of 4, 13, 27, 58 and 71) leave no deterministic trace; review waves and checkpoints remain their check. The developer relies on that judgment; the target is the rules agents break repeatedly, not every rule.
- **The cheapest wins are confinement and command-pattern hooks.** Rows that name a path (31, 40-41, 56, 83, the writes in 1 and 14, and 67 only where each agent runs as its own session or process) can be confined: the sandbox, with the unsandboxed retry off, for shell commands, and `Read` or `Edit` permission rules for the file tools, each needed where the other doesn't reach. Rows that name a command (1, 14, 51, 76-77, 80-81) take a hook or a command-pattern deny, which catches the usual form, not every form. Repo-level hooks and permission rules hold in local sessions and in single-repository cloud sessions started on the repo, not in a project's cloud threads or multi-repository sessions; the sandbox and managed or user-tier settings hold only on machines that install them; and where a work environment forbids repo hooks and settings, a rule that matters there also needs a result check.
- **Many process rules are about gitignored files** (`commit-message.md` in row 3, and `tmp/` in rows 16, 18, 25, 27, 29 and 58): CI never sees them, so their deterministic check runs in the session, as an advisory Stop hook or a check before the checkpoint. Only Result checks, at prek and in CI, block. Row 2's draft becomes the commit message, so a commit-msg lint and CI can check it.
- **Several procedures could become commands** (rows 7, 18, 20, 28, 63, 68): a brief builder and a snapshot command remove rules rather than enforce them.
- **Model judges fit a few content rules** (rows 24, 34-37, 84), each tied to a file path or a tool call a hook can select.
- **Few rules are enforced today.** The repo's own checks enforce rows 6, 8, 9, 12, 45 and 69-72 (in CI; rows 8, 71 and 72 in part) and row 38's results; the harvester carries row 57; `.gitignore` prevents rows 5 and 82 without checking them; and a hook outside the repo carries rows 1 and 14 (the push), which other developers' machines don't have.
- **What could carry the checks** is the subject of [the companion search](2026-12-14-prose-rule-enforcement.md): Claude Code's own hooks, permissions and sandbox under managed settings, with a rule engine that runs the same rules at PreToolUse, at Stop and in CI.
