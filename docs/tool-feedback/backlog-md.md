# Backlog.md

Feedback for [Backlog.md](https://github.com/MrLesk/Backlog.md), the leading task store in [the task-management prior-art note](../prior-art/2026-11-12-task-management-for-humans-and-agents.md). Read in source at 52b4ea3 (v1.55.3), and checked by running 1.55.3 in a sandbox on 2026-11-14 (the note's "Verified by running"). None of these has been raised upstream by this repo; one was reported there by someone else.

## A task file can run a shell command

- **Where:** `src/core/backlog.ts:3347-3372`, `src/utils/status-callback.ts:26-60`.
- **What:** a task's frontmatter key `onStatusChange` is run as `sh -c <command>` when the task's status changes. A task file that arrives in a pull request, for example a task filed by another repo's agent, can carry a command that runs on the next status change, by a person or an agent.
- **Evidence:** read in source; confirmed by running: `onStatusChange: "touch CALLBACK_RAN"` in a task file ran when `backlog task edit 1 -s Done` changed its status.
- **Suggested fix:** take the callback only from the project config (or an allowlist there), never from a task file; or require an explicit config flag before per-task callbacks run.

## Claiming a task isn't atomic

- **Where:** claims are status plus assignee by convention (`src/guidelines/agent-guidelines.md:95,386-387`); the per-task lock lasts only for one edit (`src/file-system/operations.ts:735-760`).
- **What:** two agents in parallel worktrees can both set a task to In Progress with themselves as assignee.
- **Suggested fix:** a `task claim` command that checks status and assignee and writes them under the existing lock in the git common directory, so the claim is shared across worktrees.

## ID generation fetches and prunes by default

- **Where:** `src/git/operations.ts:605-634`, `src/utils/id-generators.ts:45-60`.
- **What:** with the default `remoteOperations: true`, creating a task runs `git fetch origin --prune`, which deletes stale remote-tracking refs and needs the network. Read-only commands do too: `backlog search` runs the same fetch first.
- **Evidence:** read in source; confirmed by running: creating one task deleted a stale `origin/stale` ref, and with `remote_operations: false` the next create left another in place. `backlog search` against an unreachable `origin` ran `git fetch origin --prune --quiet --no-recurse-submodules` (traced with `strace` at v1.55.3, 2026-11-21) and took ten seconds; with `remote_operations: false` it ran none.
- **Suggested fix:** document the side effect beside the setting, or make pruning a separate opt-in.

## `init --defaults` writes an always-run instruction into `AGENTS.md`

- **Where:** `src/core/init.ts:276-300`, `src/agent-instructions.ts:126-210`.
- **What:** a non-interactive `init --defaults` creates (or appends to) `AGENTS.md` with a block marked `<CRITICAL_INSTRUCTION>` telling agents to run `backlog instructions overview` at the start of every conversation. Repos that keep `AGENTS.md` hand-written, or deliver live state through a SessionStart hook instead, have to pass `--agent-instructions none`.
- **Evidence:** confirmed by running `init Test --defaults` in an empty repo: it created a 24-line `AGENTS.md` and `backlog/config.yml`, and nothing else.
- **Suggested fix:** default to no agent instructions in non-interactive mode, or say in the init summary which files it changed.

## The terminal viewer pulls backticked paths out of their sentences

- **Where:** `src/ui/code-path.ts:45-97` (`transformCodePaths`), applied to the description, checklist items, plan, notes, comments and summary in `src/ui/task-viewer-with-search.ts:1703-1807`.
- **What:** in the terminal task view, any backticked string with a slash or a file extension is removed from its line and listed on a line of its own after that line's text, unless it is the line's only path and fewer than ten other characters remain. A sentence that names several paths loses them: "the extra files in `backlog/` (`focus.yml`, `BOARD.md`, `README.md`, `outbox/`) don't confuse it" shows as "the extra files in ( , , , ) don't confuse it", with the paths listed below the paragraph. Backticked strings without a slash or extension (`performer`) stay in place. The `--plain` output keeps paths in place (`transformCodePathsPlain`), so agents aren't affected. In the same view, `**bold**` markers showed as typed (seen, not traced in source).
- **Evidence:** seen by the developer in the terminal board on 2026-11-17 (task AD-1), then read in source at v1.55.3.
- **Suggested fix:** style a path where it stands, as the isolated-path branch already does, and never move it.

## Dependency cycles: MCP edits refuse them too (nothing to file)

- **What:** the CLI refuses an edit that would create a cycle ("These dependencies would create a cycle: TASK-2 -> TASK-1 -> TASK-2"), confirmed by running. MCP `task_edit` refuses one with the same check, because both go through the same core edit path.
- **Evidence:** *verified in source* at 3f6349b (v1.57.4): `task_edit` calls `editTask` (`src/mcp/tools/tasks/handlers.ts:493-517`), which maps `dependencies` into the update input (`src/utils/task-edit-builder.ts:104-106`) and calls `core.editTaskOrDraft` (`src/core/backlog.ts:3177-3202`). That reaches `applyTaskUpdateInput`, whose `resolveDependencies` (`src/core/backlog.ts:2635-2678`) calls `validateDependencies` both for a replaced list (`dependencies`, the only dependency input `task_edit` takes) and for added ones (`addDependencies`, used by the CLI). `validateDependencies` throws "These dependencies would create a cycle" (`src/utils/task-builders.ts:67-134`, the throw at `:122`), which the MCP handler returns as a `VALIDATION_ERROR`. Drafts edited through `task_edit` go through `applyTaskUpdateInput` too (`src/core/backlog.ts:3160`), and so do drafts it promotes (`:3225`, validated again under the new ID at `:3238`). Upstream's own test covers the MCP path ("rejects self-referential and cyclic dependencies through task_edit", `src/test/mcp-tasks.test.ts:1303-1329`). The same check and test were already in v1.55.3 (`src/utils/task-builders.ts:119-121`, `src/test/mcp-tasks.test.ts:1273`). Not run.
- **Why the earlier reading missed it:** `src/utils/task-builders.ts` contains a literal NUL byte (in a `join` separator, `:197`), so `grep` treats the file as binary and prints no matching lines from it: ugrep skips it without a word, and GNU grep prints only "binary file matches". `grep -a` finds the check.
- **Upstream:** not part of the Backlog.md issues; there is nothing to report.

## Milestone edits drop custom frontmatter keys

- **Where:** `src/file-system/operations.ts:1971-1979` (`serializeMilestoneContent`), used when a milestone is created or edited (`:2184`, `:2241`).
- **What:** a milestone file is rewritten with only `id`, `title` and `due_date` in its frontmatter, so any other key is dropped, unlike task files, which keep keys Backlog.md doesn't know. The body is kept.
- **Evidence:** read in source at v1.55.3; not yet confirmed by running.
- **Suggested fix:** keep unknown frontmatter keys on milestones, as on tasks.

## Setting a task's status to `Draft` demotes it

- **Where:** `src/core/backlog.ts:3219-3262` (`demoteTaskWithUpdates`), `src/utils/task-links.ts:65-77`.
- **What:** `backlog task edit <id> -s Draft` moves the task to `drafts/` with a new `DRAFT-<n>` ID and removes the old ID from every other task's `dependencies` and `references`, as `task demote` does. `task create --help` lists `Draft` among the valid statuses, so a status edit can drop links silently.
- **Evidence:** read in source at v1.55.3; not yet confirmed by running.
- **Suggested fix:** refuse `Draft` as a status in `task edit` and point to `task demote`, or ask before removing other tasks' links.

## Config migration rewrites `config.yml` before each command

- **Where:** `src/cli.ts:1033-1060` (the migration run before each command), `src/core/backlog.ts:1803-1927` (legacy milestones and `ensureConfigMigrated`), `src/core/config-migration.ts` (`needsMigration`), `src/core/prefix-migration.ts:20-124` (the draft-prefix migration), `src/file-system/operations.ts:2341` (`saveConfig`).
- **What:** before each command, even a read-only one, Backlog.md writes the whole of `config.yml` again with its own set of keys, dropping comments and keys it doesn't know, when any of three things holds:
  - the file lacks `default_port`, `auto_open_browser`, `remote_operations` or `auto_commit`. `needsMigration` also lists `project_name` and `statuses`, but the parser fills those in when they're absent (`src/file-system/operations.ts:2468,2471`), so leaving them out never triggers a rewrite;
  - it lacks `task_prefix`. That starts the one-time draft-prefix migration, which writes `task_prefix: "task"` (the prefix new IDs already default to) and renames any `drafts/task-*.md` to `draft-*.md`;
  - a `milestones:` line at any indent lists at least one value. That also creates a milestone file for each value.
- **Evidence:** confirmed by running v1.55.3 in scratch git repos on 2026-11-24. Each config held a comment and an unknown key, and the command run was `backlog task list --plain`.
  - Only `default_port` missing: the comment and unknown key were dropped, seven default keys were added, and `task_prefix` was kept.
  - The four keys present but no `task_prefix`: the comment and unknown key were dropped, and `labels`, `date_format` and `task_prefix: "task"` were added.
  - `milestones: ["v1"]`, at the top level or nested under another key: rewritten, and `backlog/milestones/m-0 - v1.md` created. An empty or bare `milestones:` left the file unchanged.
  - The four keys and `task_prefix` present, with `project_name` or `statuses` left out: the file stayed byte-identical after `task list` and `search`.
- **Suggested fix:** write only what changed (the added defaults, the `task_prefix` line, the removed `milestones` key), keeping the rest of the file as written.

## `search` writes folders and skips archived tasks

- **Where:** `backlog search` (1.55.3).
- **What:** a search creates the empty `decisions/`, `docs/`, `drafts/` and `milestones/` folders in the backlog directory where they're missing, so a read-only use writes to the tree. It also searches only `tasks/`: a task in `archive/tasks/` or `completed/` is never found.
- **Evidence:** confirmed by running in a scratch backlog, 2026-11-21: the folders appeared after one search, and a word present in `tasks/`, `archive/tasks/` and `completed/` matched only the `tasks/` file.
- **Suggested fix:** create folders only in commands that write; offer an `--archived` (or `--all`) option to search the archive folders.

## The assignee filter treats `alex` and `@alex` as different people

- **Where:** `backlog task list -a <name>`, and the names `-a` stores on `task create` and `task edit` (1.57.2).
- **What:** `-a` stores each name as typed, so one task can hold `alex` and another `'@alex'`. The task view shows both as `@alex`, but `task list -a @alex` finds only the task that stored the `@`, and `-a alex` only the other. Two tasks that look the same in the views filter differently. The filter does ignore letter case.
- **Evidence:** confirmed by running 1.57.2 in scratch git repos on 2026-11-25: `-a "@alex,sam"` stored `'@alex'` and `sam`; `task <id> --plain` printed `Assignee: @alex, @sam`; `task list -a alex` and `-a @alex` each listed only the tasks holding that exact form; `-a @ALEX` matched `'@alex'`.
- **Suggested fix:** ignore one leading `@` when the filter compares names, or add it when a name is stored.

## An open browser tab keeps the server busy when a branch holds a task under an older file name

- **Where:** `backlog browser` with `check_active_branches: true` (1.57.4). Each read the page makes calls `refreshTasksForTaskRead` (`src/server/index.ts:1046` for search, `src/core/backlog.ts:1121-1167`). Copies of an ID whose file names carry different titles stay separate identities unless a creation time links them (`mergeRenamedIdentities`, `src/core/task-identity-index.ts:223-252`), and a day-only `created_date` gives no creation time (`creationSecond`, `:202-210`). The same title difference also marks the ID for branch-fallback hydration (`idsWithDifferentFilenameTitles`, `:181-200`, called from `src/core/content-store.ts:1902` and `src/core/task-loader.ts:414`). Which comparison then changes on every refresh wasn't traced.
- **What:** while one tab is open, the server keeps sending `tasks-updated` over the page's WebSocket connections, the page answers with `GET /api/search` (`src/web/App.tsx:853-854`), and that read publishes another change: in one minute, 62 searches and 124 `tasks-updated` messages over the tab's two connections. Nothing changes on disk. The loop runs for as long as the tab is open, even when nobody is looking at it. In this repo the trigger is a task renamed on `main` (its title changed, which renames the file) whose `created_date` has no time, while older local branches still hold the file under its old name: AD-164, AD-180 and AD-199 were renamed on 2026-11-27, and 24 of the repo's 92 local branches, last committed between 2026-11-17 and 2026-11-26, keep their old names. Branches stay in the scan for `active_branch_days` (30) after their last commit, so the loop ends by itself only when the last such branch ages out or is deleted.
- **Evidence:** confirmed by running 1.57.4 on 2026-12-06, with a headless Chromium tab on the board, server CPU read from `/proc/<pid>/stat`, and the tab's requests counted over the DevTools protocol:
  - in a worktree of this repo: 79 to 90% of one core for the server (and 24% for the tab's renderer); with no tab, under 0.1%. On the developer's laptop a server left open for 2 days 20 hours had averaged 62% of a core;
  - in a scratch clone with the same branches as local branches: 92%; the same clone with `check_active_branches: false`: 0%, no requests; with the branches only as remote-tracking refs: 0%;
  - reducing the branch list one chunk at a time left one branch, `ad-336-dependency-free`, which alone loops (48%). The same branch with its three task files renamed to the names on `main`, and nothing else changed, stays idle (0%).
  - In every run on 2026-12-06 the server also failed to set up its file watchers (`EMFILE` from `fs.watch`, with the user's 128 inotify instances in use by other programs; logged only under `DEBUG=1`). The idle runs failed the same way, so the watchers aren't the trigger, but such a server doesn't see changes on disk until a page reads again.
  - On 2026-12-07, after the 24 branches were deleted and the inotify instance limit raised to 1024, the same worktree run with a tab open used 0% of a core over 30 seconds, made no requests, and set up its watchers without `EMFILE`.
- **Upstream:** reported as [MrLesk/Backlog.md#1301](https://github.com/MrLesk/Backlog.md/issues/1301) (open, 2026-12-01) for two different tasks that share an ID; no fix on `main` as of 2026-12-06. An earlier loop with another trigger, [#834](https://github.com/MrLesk/Backlog.md/issues/834), was fixed in v1.49.2. Not yet added there: one task renamed on one branch, with a day-only `created_date`, triggers it too.
- **Suggested fix:** publish a change only when the merged result differs from the last one published, so an unresolved ID can't flip from one read to the next; and treat an ID whose copies differ only in file name as one task when their front matter otherwise agrees.
- **Workaround here:** delete the local branches that still hold the old names once their work is on `main` (none is an ancestor of `main`, so each needs checking by hand), or keep the board's tab closed when not in use.
