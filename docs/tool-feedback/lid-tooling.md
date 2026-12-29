# lid-tooling (`lidc`) feedback

Bugs and proposed enhancements for [lid-tooling](https://github.com/EtaCassiopeia/lid-tooling), which provides `lidc`, LID's coherence checker, and with it an LSP server (`lid-lsp`), an MCP server (`lid-mcp`), and plugins for VS Code, IntelliJ and [Orca](https://github.com/stablyai/orca). This repo runs `lidc` as `mise run lid`: 0.3.0 when the entries below were written, and 0.5.0 for the runs dated 2026-12-25. The bugs and enhancements (a) to (f) come from a source read at `1f5627d` (2026-06-10); their paths are relative to that repo and their line numbers are at that commit. The other front ends were read at `7b94ce2` (2026-12-08), and the Orca plugin at `fa22859`. Bugs 7 to 13 and enhancement (i) were read at `08cd2f7` (2026-12-08), and that revision was built and run on this repo on 2026-12-09. Everything was re-checked against `fa22859` (2026-12-09, 21:16 US Eastern), after the v0.4.0 release: the issues' state, the fixes, and the behaviour bugs 7 to 13 describe, which is unchanged there. Their line numbers stay at `08cd2f7`, though several of the files they cite have changed since. The wider context is in [the process prior-art note](../prior-art/2026-11-09-agentic-development-process.md).

**Upstream status:** after this page was shared with the maintainer, on 2026-12-07 they filed bugs 1 to 6 among issues #68 to #79; each of those bugs' *Raised upstream* line names its issue. Most of those issues carry a triage comment with a root cause, a plan, and a failing property test in `crates/lid-core/tests/open_bug_properties.rs` that the fix must make pass; #77 was a design question. By 2026-12-09 all seven were fixed and closed, and v0.4.0, released that evening, carries every fix. Bugs 8 to 13, found on 2026-12-09, haven't been raised, and v0.4.0 ships them, since it is the first release whose `lid-mcp` exposes its tools; bug 7 is a limit upstream already records in #109; and the enhancements haven't been filed.

**Suggested order:**
1. Report bugs 8 to 13, which v0.4.0 ships; optionally add bug 7's `next:` key and parallel-worktree case to #109.
2. Propose (g), which needs a home for project settings, since #77 settled path classification without a config file.
3. Then (e), which is small and conflicts with nothing in LID. (d) and (i) need no proposal: v0.5.0 shipped both.
4. Then (c), and (a) and (b), which need new inputs. (a) and (b) are [AD-189](../../backlog/tasks/ad-189%20-%20Propose-runner-proven-coverage-and-per-spec-staleness-to-lidc.md)'s, after a talk with Habeas Codicem's author ([AD-220](../../backlog/tasks/ad-220%20-%20Talk-to-Habeas-Codicem-s-author-about-a-host-neutral-evidence-model.md)).
5. Hold (f), and hold (h) until this repo's own order check has run ([AD-391](../../backlog/tasks/ad-391%20-%20Sort-EARS-specs-by-ID-within-each-section-and-lint-the-order.md)).

## How `lidc check` works

As read at `1f5627d`, except where it says otherwise:
- **Checks:** fourteen are registered at `7b94ce2` (`crates/lid-core/src/checks/mod.rs`): the thirteen at `1f5627d` plus `misplaced-ears`. This repo runs three of them: `coverage`, `reverse-orphan` and `spec-id-format`.
- **EARS lines:** one regex per line, `- [x| |D] **ID**: text` (`parse/markdown.rs:38-41`).
- **`@spec` citations:** any line containing `@spec`, and every ID-shaped token with a digit on that line, so comma lists work (`parse/source.rs:94-112`). Since then, #72 limits each `@spec` to the ID list right after it.
- **Citation kind:** decided from the file's path (`parse/source.rs:126-169`).
- **Staleness:** none. `audited_sha` is parsed but never read.
- **Purity:** checks are pure functions over the loaded repo (`checks/mod.rs:1-10`). Anything that needs test results or a git base ref therefore needs a new input.
- **Other front ends (at `7b94ce2`; the Orca plugin at `fa22859`):** `lid-lsp` runs every check after each reload of the repo and publishes the findings as diagnostics and as a status-bar count. At `fa22859` the Orca plugin's status item shows `lid-lsp`'s count of every check (`lid/checkSummary`, requested at `extensions/orca/src/server.ts:91`). `lid-mcp`'s `lid_check` takes an optional list of checks and runs all of them without one.

## Bugs

### 1. Coverage passes vacuously under a directory named `test` or `tests`

- **Where:** `parse/source.rs:137-142`, called with absolute paths from `repo.rs:91,110`.
- **What:** a citation's kind is tested on its absolute path. In a checkout under any directory named `test` or `tests`, every code citation counts as a Test citation, so `coverage` passes for every `[x]` spec.
- **Suggested fix:** classify on the path relative to the repo root.
- **Raised upstream:** [#68](https://github.com/EtaCassiopeia/lid-tooling/issues/68), fixed in #146, released in v0.4.0.

### 2. Citations in `.sh` and other script files are invisible

- **Where:** `parse/source.rs:144-150`.
- **What:** outside test locations (a `test` or `tests` directory, or a test file name), files whose extension isn't on the code list are classed Other. Their `@spec` citations escape both `reverse-orphan` and `coverage`. In this repo that covers the SessionStart hook script, and `tools/parallel-sessions/orca-launch`, a shell script with no extension. (The eval `case.yaml` files are Other for a different reason; see item 4.)
- **Suggested fix:** add shell and other script extensions to the code list, and make the list configurable. For files with no extension, take the language from a `#!` line.
- **Raised upstream:** [#76](https://github.com/EtaCassiopeia/lid-tooling/issues/76), fixed in #148, released in v0.4.0. The fix widens the extension list and leaves files without an extension as Other, but v0.4.0 also lets an arrow doc list a file under `### Code` (#77), which covers `orca-launch` once this repo has arrow docs ([AD-170](../../backlog/tasks/ad-170%20-%20Fill-in-the-arrow-overlay-docs-arrows-index-yaml-with-the-repo-s-segments.md)). The `#!` suggestion isn't needed.

### 3. Malformed IDs: one aborts the run, one is silently skipped

- **Where:** `parse/markdown.rs:38-41`.
- **What:** a spec-shaped line whose ID has no digit aborts the whole run with exit 2. An ID containing lowercase letters is silently not a spec, with no finding.
- **Suggested fix:** report both as findings from `spec-id-format`, rather than as a load error or nothing.
- **Raised upstream:** [#69](https://github.com/EtaCassiopeia/lid-tooling/issues/69) for the aborted run, and [#70](https://github.com/EtaCassiopeia/lid-tooling/issues/70) for the lowercase ID among other near-miss spec lines. Both are fixed (#69 in #150, #70 on 2026-12-09) and released in v0.4.0.

### 4. Tests defined in data files can't be counted as tests

- **Where:** `parse/source.rs:129-135`: a `.md`, `.yaml` or `.yml` file is Spec under `docs/.../specs` and Other everywhere else, before the path's test markers are looked at.
- **What:** some test suites define their tests as data, not code. This repo's `claude plugin eval` cases are directories with a `case.yaml` (which lists the case's specs in `# @spec` comments), a `prompt.md` and grader files, and the runner, not pytest, runs them. lidc ignores those citations entirely, even as orphans. Checked with lidc 0.3.0: a `# @spec` line citing an undefined ID in a `case.yaml` gave no finding. So a spec checked only by an eval had no Test citation, and the repo worked around it by repeating every eval-checked spec in a comment block in each eval-tested skill's pytest file (`tests/test_prior_art_skill.py`, `tests/test_session_wrap_up_skill.py`, `tests/test_task_tracker_skill.py`), held complete by tests. That block said only that some case covered a spec, not which. The `case.yaml` files are 76 of the files carrying `@spec` here, all under `evals/<skill>/`.
- **Suggested fix:** a configurable list of path globs whose files count as Test whatever their extension (for example `evals/**/case.yaml`), read from the repo, perhaps beside `docs/arrows/index.yaml`. Fixing item 2's configurable code list the same way would cover both.
- **Raised upstream:** [#77](https://github.com/EtaCassiopeia/lid-tooling/issues/77), fixed in v0.4.0 without a config file: a directory named `evals` now marks test files, YAML eval cases under it included, and an arrow doc's `### Tests` and `### Code` reference lists name files the conventions miss. This repo's `evals/<skill>/case.yaml` files count as tests from v0.4.0 on, and its pytest files no longer repeat their citations; a comment block remains only for specs a manual script checks, since a citation in `manual.md` counts as Other (run with lidc 0.5.0, 2026-12-25).

### 5. Text inside string literals counts as a citation

- **Where:** `parse/source.rs:94-112`: any line containing `@spec` is a citation, wherever on the line it appears.
- **What:** a test whose fixture text holds an annotation (for example a string `"# @spec WRAP-RUN-008\n"` that a test writes into a synthetic repo) cites that ID as far as lidc knows. With a real ID, `coverage` counts a spec as tested that no test exercises; with a made-up one, `reverse-orphan` fails. Checked with lidc 0.3.0 on this repo's `tests/test_interactive_scenarios.py`, which now assembles its fixture annotations from `"# @" + "spec"` to avoid it.
- **Suggested fix:** in source files, count `@spec` only in comments (after the language's comment marker, outside string literals), or at least only when the line starts with a comment.
- **Raised upstream:** [#71](https://github.com/EtaCassiopeia/lid-tooling/issues/71), fixed in #147, released in v0.4.0.

### 6. A duplicate ID written as a near-miss spec line isn't reported

- **Where:** `parse/markdown.rs:38-41`: a line that doesn't match the spec-line pattern isn't loaded, so the duplicate check never sees it.
- **What:** on 2026-11-21 `docs/intent/session-wrap-up/session-wrap-up-specs.md` held two different WRAP-GATE-040 specs, and `mise run lid` reported no findings; two review readers found it by grepping the ID. The duplicate never reached git, so its exact form is lost. lidc 0.3.0 does report a well-formed duplicate as a `spec-id-format` Error, but not a second definition written with a marker before the colon (`- [x] **CORE-002** *(eval)*: …`), one of #70's near misses. Checked on 2026-12-08 with `lidc check --only spec-id-format` on a fixture repo whose specs file defines CORE-001 twice in the standard form and CORE-002 once in each form: it reported CORE-001 only.
- **Suggested fix:** #70's report of near-miss spec lines covers it.
- **Raised upstream:** covered by [#70](https://github.com/EtaCassiopeia/lid-tooling/issues/70), which names this case, fixed in v0.4.0. This page used to say any duplicate went unreported, which was wrong.

### 7. The next free spec ID can be one that was deleted

- **Where:** `crates/lid-core/src/spec_ids.rs:75-96` at `08cd2f7`, behind `lid-lsp`'s completion of a new spec line.
- **What:** the module says IDs are never reused (`spec_ids.rs:4-6`), and LID says "Deleted IDs are not reused — git preserves the history" (`SKILL.md:132`). But `next_spec_id` offers the highest number among the IDs present now, plus one. When the highest ID of a prefix has been deleted, completion offers that ID again, and a citation or note that still names the old spec then silently points at the new one. Verified in source, not run. The same rule sees only the files of one checkout, so two agents adding specs in parallel worktrees get the same next ID; that is in the nature of a per-checkout rule, not observed here.
- **Suggested fix:** take the highest number from the prefix's history as well, for example the highest number ever cited by `@spec` or named in git history for that spec file, or let a spec file record its highest number issued (a `next:` frontmatter key that completion reads and bumps, which needs no git history).
- **Raised upstream:** a known limit. The plan comment on [#109](https://github.com/EtaCassiopeia/lid-tooling/issues/109) lists it as out of scope, and `crates/lid-core/src/checks/spec_id_format.rs:11-13` defers it to planned staleness checks. That comment already says completion can offer a deleted highest ID again and that catching it needs git history. Not recorded there: the `next:` key, which needs no history, and the parallel-worktree case. At most a comment on #109.

### 8 to 12. `lid-mcp` gaps found by driving it

Bugs 8 to 12 come from driving `lid-mcp` built from `08cd2f7` over stdio on 2026-12-09: read-only tools against this repo, write tools against a scratch copy. Each is verified by a run and in source, and none is tracked upstream. What worked well: `lid_find_spec_references` matched `git grep` exactly, with file, line and kind; `lid_check` gave the same findings as `lidc`; the write tools made clean, minimal edits; every call took under 5 ms.

- **8. The server never reloads after files change outside it.** After an agent's own Edit tool adds a citation and flips a marker, `lid_find_spec_references`, `lid_search` and `lid_check` keep answering from the first snapshot, and calling `lid_discover` again returns the cached copy. Only a write through `lid-mcp` refreshes it. `RepoRegistry::get_or_discover` returns any cached entry (`crates/lid-mcp/src/registry.rs:31-56`), keyed by the path given rather than the discovered root, so a subdirectory as `project_root` gives a second snapshot that can disagree; `rediscover` runs only after the write tools. Discovery takes about 40 ms on this repo, so re-discovering when a watched file's mtime changes, or per call, would be cheap; `lid-lsp` already reloads on saves and file events.
- **9. Spec filters ignore ID boundaries and segment ownership.** `lid_list_specs` with `segment_id=PRIOR-SRC` also returns the 23 PRIOR-SRCH-* specs, and `segment_id=prior-art-search` returns nothing, since the parameter matches spec IDs, not segments. `lid_get_segment` upper-cases the segment ID and matches it as a spec prefix: on the scratch copy a segment named `task` claimed every TASK-* spec, and `task-tracker` got none. Both use a bare `starts_with` (`tools/list_specs.rs:35,45-49`, `tools/get_segment.rs:66-72`), while `lid-core` already has the right lookups (`crates/lid-core/src/repo.rs:310-344`). `LidRepo::segment_spec_file` matches the `<segment>-specs.md` file by name, so `lid_get_segment`'s fix stands alone; `spec_files_owning` requires the `-` after the prefix and goes through `effective_prefix`, which here falls back to the path-derived prefix until bug 13 is fixed, so a prefix filter built on it would give no TASK-* spec an owner in this repo before then.
- **10. Failed calls come back as successes.** Every tool returns failures as text starting `error:` with `isError: false` (for example "error: spec already exists: PRIOR-SRC-010"), since each handler ends in `.unwrap_or_else(|e| format!("error: {}", e.message))` (`crates/lid-mcp/src/server.rs:58` and the other tool methods). MCP defines `isError: true` for tool errors, which lets an agent tell a failed write from a successful one without parsing prose.
- **11. `lid_check` hides what `lidc check` reports.** An unknown check ID is ignored rather than rejected, so `checks=["reverse_orphan"]` (snake case) runs nothing and reports 0 findings, where `lidc check --only reverse_orphan` exits 2 (`tools/check.rs:50-58`); findings carry no line number (`check.rs:80`); and `total` leaves out Info findings (`check.rs:64-71,88`).
- **12. `lid_add_spec` places and validates specs loosely.** It appends at the end of the specs file, not under the matching section (`crates/lid-core/src/edit.rs:457-470`); it accepted a WRAP-* ID into the TASK specs file, because that file declares no `prefix:` (bug 13); and given a mistyped segment it created a new folder and specs file for a segment in neither `index.yaml` nor the tree (`edit.rs:301-315`). An optional `after` or `section` input, and an error for an unknown segment, would fix it.

Minor: a segment scaffolded by `lid_add_segment` gets an LLD ending in `## Decisions` (`crates/lid-core/src/scaffold.rs:97`), which `lld-decisions` immediately flags for lacking `## Decisions & Alternatives` (`checks/lld_decisions.rs:66`).

### 13. The spec prefix is read only from the specs file, where LID 1.2 placed it

- **Where:** `crates/lid-core/src/parse/markdown.rs:351-374` at `08cd2f7`; otherwise a prefix is derived from the path (`repo.rs:298-308`). Documented at `fa22859` in `docs/project-layout.md:247-251` ("Prefix") and `docs/checks.md:95-100` (`path-coherent-prefix`); `checks/path_coherent_prefix.rs:1-6` requires the declared prefix to equal the path-derived one, citing the LID 1.2.0 convention.
- **What:** lid-tooling follows LID 1.2 here by design. LID 1.4's LLD template moved `prefix:` to the design doc's frontmatter ("`prefix:` is the authoritative bridge from the human name to the namespace") and says folder names "need not equal this prefix" (`references/lld-templates.md:7`). This repo follows 1.4: all 11 of its LLDs declare a prefix that differs from their folder name (`prefix: TASK` in `task-tracker/task-tracker-design.md`). So here no specs file has a declared prefix: `path-coherent-prefix` passes vacuously, `lid_add_segment task-tracker` reported the prefix as `TASK-TRACKER`, and `lid_add_spec` accepted a foreign ID (bug 12). The scaffold for a new segment writes `prefix:` into the specs file rather than the LLD (`scaffold.rs:85-99`). This is a LID 1.4 alignment, like the closed #80 and #81, not a slip.
- **Suggested fix:** read the LLD's `prefix:` (and `parent:`), falling back to the specs file; have `LidRepo::effective_prefix` prefer it over the path-derived fallback; and stop `path-coherent-prefix` requiring the prefix to equal the folder path, as LID 1.4 allows them to differ (drop it, or compare the specs file's `prefix:`, where present, with the LLD's). Reading the LLD's prefix without that last change would warn on all 11 segments here.
- **Raised upstream:** no.

Minor: the Cargo workspace version is 0.2.1 at `1f5627d` while the CHANGELOG says 0.3.0, and `Cargo.toml:10` names a different repository URL. Raised upstream as [#79](https://github.com/EtaCassiopeia/lid-tooling/issues/79), fixed in #151.

## Proposed enhancements

Each enhancement fits `lidc`'s design, and none conflicts with LID's rule that revisions change text, not IDs. None has been raised upstream; (d) and (i) shipped in v0.5.0 all the same.

### (a) Staleness per spec by content hash

- **What:** an `[x]` marker and a citing test say nothing about whether either changed since someone judged that the test checks the spec.
- **Evidence:**
  - [2119](https://github.com/Unsupervisedcom/2119) hashes the requirement text plus each covering test block, so any edit voids recorded verdicts (`src/hash.ts:12-28`, `src/annotations.ts:61-131` at 652891f).
  - [Habeas Codicem](https://github.com/nikomatsakis/habeas-codicem) fails with a diff when a requirement's text or its cited lines change (`src/evidence.rs:321-420` at 2e8083f).
- **Suggested fix:**
  - Hash each `[x]` spec's normalized text together with the block of each Test citation.
  - Record `{id, hash, verdict}` in a committed file.
  - Add a `lidc stamp` subcommand to write entries, and a `staleness` check that emits the existing `Category::Staleness`. No git is needed.
  - A smaller first step: segment staleness from `audited_sha`, which LID's audit checklist already specifies.
- **Size:** medium, roughly 500-800 lines.

### (b) Coverage proven by the test runner

- **What:** `coverage` checks only that a test file cites the ID. The test may be skipped, never run, or failing.
- **Evidence:**
  - [Spec Engine](https://github.com/spec-engine/spec-engine) joins `@spec` tags to JUnit results by file (`packages/engine/src/check/proven.ts:1-60` at 1f844fd).
  - [Shallnot](https://github.com/RachidChabane/shallnot) binds tests to requirements from JUnit results only.
- **Suggested fix:** a `--results <glob>` option that reads JUnit XML, and a `proven-coverage` check:
  - a failure is an Error;
  - no result is a Warning;
  - a pass proves the spec.
- **Size:** medium, roughly 400-700 lines.

### (c) Guarding against lost links

- **What:** under `--fail-on warning`, an `[x]` spec that loses its last test citation already fails `coverage`. Two gaps remain:
  - nothing requires an `[x]` spec to keep a Code citation;
  - flipping `[x]` to `[ ]`, or deleting a spec together with its citations, silences the check.
- **Evidence:** Spec Engine's guard against a base ref (`packages/engine/src/guard/losses.ts:61-154`).
- **Suggested fix:**
  - An opt-in check for `[x]` specs with no Code citation.
  - A `--base <ref>` mode reporting specs that were downgraded or removed along with their last citation. It must report Warnings only, since LID allows deleting specs that are no longer wanted.
- **Size:** small for the first part; medium for the second, which needs git.

### (d) Impact query from changed files

- **What:** a cascade has no mechanical starting list of the specs and segments a change touches.
- **Evidence:**
  - [specspan](https://github.com/nripankadas07/specspan) (`src/specspan/analyzer.py:617-654` at d0c1fe0);
  - [V-Model](https://github.com/leocamello/spec-kit-v-model) (`scripts/bash/impact-analysis.sh:194-260` at e050c7b);
  - LID's audit checklist already maps changed files to segments.
  - The same lookup answers an agent's "which segment owns this file?". [The in-repo architecture-maps note](../prior-art/2026-11-17-in-repo-architecture-maps.md) found no map tool worth adopting over LID's own tree, and has agents answer that question with its lookup rule for now (`git grep` for `@spec`, then the HLD Components table).
- **Suggested fix:** a `lidc impact --files` query with JSON output. It maps a changed file to the citations in it, then to spec IDs and their nodes, then to dependents through `index.yaml`. It's the inverse of the MCP spec-reference lookup, and the caller supplies the file list.
- **Size:** small to medium, roughly 200-400 lines.
- **Shipped:** v0.5.0 has `lidc impact <file>…` (and `lid_impact` in `lid-mcp`), with `--json` and `--transitive`. Run here with 0.5.0 on 2026-12-25, it lists the specs each file cites, and no segments or dependents, since `docs/arrows/index.yaml` is still empty ([AD-170](../../backlog/tasks/ad-170%20-%20Fill-in-the-arrow-overlay-docs-arrows-index-yaml-with-the-repo-s-segments.md)).

### (e) EARS-quality lint

- **What:** EARS form and one obligation per spec are checked only by reviewers, in prose.
- **Evidence:** [letspecify](https://www.npmjs.com/package/letspecify) 0.34.0 has deterministic rules for one obligation, one of the five EARS forms, and no declared imprecise terms. Measured on 2026-11-10 on this repo's 438 spec lines then (there are about 1,300 now, not re-measured):
  - the EARS-form rule passes all of them today;
  - up to 80 lines have more than one `shall`, so a single-obligation rule needs a baseline first.
- **Suggested fix:** an `ears-lint` check at Warning or Info level, with a project-supplied list of imprecise terms. That needs a home for project settings, which `lidc` lacks (see (g)). It must tolerate trailing markers such as `*(eval)*`.
- **Size:** small, roughly 150-250 lines.

### (f) Report of unclaimed code, and two-way pairing

- **What:** `orphan` covers design and spec files only. `implementing-artifacts` checks that listed paths exist, but not that they cite the spec.
- **Evidence:** [srs-dd](https://github.com/crellia-s-l/srs-dd) pairs links in both directions and reports unclaimed files (`srs-dd/tools/srs_check.py:1114-1179` at 29e38cb).
- **Suggested fix:** an Info check listing files with no citation and no arrow-doc entry; and a check that each listed implementing artifact cites an ID from its spec file. Neither can be an Error, since LID annotates entry points only.
- **Size:** small to medium, roughly 150-300 lines.

### (g) A project's chosen checks in the editors and Orca

- **What:** a project that gates on some of the checks has no way to tell the other front ends which. `lid-lsp` publishes every check's findings as diagnostics and counts them in the status bar, and the Orca plugin's status item shows `lid-lsp`'s count of every check (`lid/checkSummary`, requested at `extensions/orca/src/server.ts:91` at `fa22859`). They then disagree with the project's own gate. Here, `mise run lid` (`--only reverse-orphan,coverage,spec-id-format --fail-on warning`) reports no findings, while every check in lidc 0.3.0 gives 208 warnings: 186 from `spec-status-counts` and 22 from `orphan` (`lidc --json check`, run on 2026-12-08). Built from `08cd2f7` and run on 2026-12-09, every check gives 205 warnings (183 and 22) against the same clean gate. Those warnings are this repo's own to fix, not lidc's: the `orphan` ones come from an empty `index.yaml` ([AD-170](../../backlog/tasks/ad-170%20-%20Fill-in-the-arrow-overlay-docs-arrows-index-yaml-with-the-repo-s-segments.md)), and nearly all the `spec-status-counts` ones from open markers on eval-only specs that a pytest comment block cited then (bug 4's workaround) and that their eval cases cite now ([AD-144](../../backlog/tasks/ad-144%20-%20Decide-when-an-eval-only-spec-is-marked-implemented.md)). But until they're fixed, and in any project that gates on a subset for its own reasons, the front ends show a count the gate doesn't.
- **Suggested fix:** a project-level default for the checks to run and the `--fail-on` level. `lidc` has no project settings file (#77 classified paths through arrow docs instead), so this needs a home, such as a key in `docs/arrows/index.yaml`, which every front end already loads. `lidc check` with no `--only`, `lid-lsp`, the Orca plugin and `lid-mcp`'s `lid_check` without a list would all read it.
- **Size:** small once project settings have a home.

### (h) Spec order within a section

- **What:** specs added over time end up beside related ones rather than in ID order, so a spec is hard to find by ID when reading a specs file. LID sets no rule on order, so this would be an opt-in check.
- **Evidence:** this repo's own specs files ([AD-391](../../backlog/tasks/ad-391%20-%20Sort-EARS-specs-by-ID-within-each-section-and-lint-the-order.md)); no upstream issue covers it.
- **Suggested fix:** an opt-in Info or Warning check that the spec lines under each heading are in ID order, set wherever (g)'s project settings live.
- **Size:** small.

### (i) Spec queries from the command line

- **What:** agents here look specs up with shell commands: the line of each ID in a range (spec IDs aren't in numeric order in a specs file), the open specs under a prefix, and every file citing an ID. `lidc` has four commands, `init`, `check`, `status` and `decisions` (`crates/lid-cli/src/main.rs:46-60` at `08cd2f7`); the per-ID and per-prefix lookups exist as `lid-mcp` tools (`lid_list_specs`, `lid_find_spec_references`, `lid_search`), which v0.3.0 doesn't expose (#120, fixed in v0.4.0), and as `lid-lsp` references and workspace symbols (`crates/lid-lsp/src/server.rs:689-690`), which need an editor or LSP client. `lid_list_specs` returns no line number (`crates/lid-mcp/src/tools/list_specs.rs:16-23`). This repo's review briefs and probes run as shell commands, so they grepped instead.
- **Evidence:** this repo's review-brief rules told every reviewer to grep for spec IDs' line numbers first, and a review on 2026-12-08 had reviewers grep task bodies for open spec IDs by hand.
- **Suggested fix:** `lidc specs [--prefix P] [--status open|implemented|deferred] [ID…]` and `lidc refs ID…`, with `--json` and `file:line` output, built on the filters `lid-mcp` and `lid-lsp` already have; and in `lid_list_specs` a `line` field, a status filter and an option to leave out the text: asking it for the open PRIOR-SRC specs returns 53 entries (28 KB) for the 23 wanted, and the unfiltered list for this repo is about 600 KB (`tools/list_specs.rs:7-13` has only `segment_id`). With (d), which maps files to specs, it covers both directions.
- **Size:** small, roughly 150-300 lines.
- **Shipped:** v0.5.0 has `lidc specs` (by `--segment`, whole ID `--prefix`, `--status` or ID, with `--json` and `--no-text`), `lidc refs <ID>…` (with `--kind`) and `lidc next-id <segment>`, and this repo's brief rules and working rules name the first two. Run here with 0.5.0 on 2026-12-25: the 16 PRIOR-RPT specs are 7,995 characters from `lidc specs --prefix PRIOR-RPT --json`, against 167,683 for their specs file; the listing without `--json` cuts each text short; `lidc refs` lists `@spec` annotations only, not an ID named in a spec's text, a design doc or a task; and `--segment` and `next-id` answer "segment not found" for every segment while `docs/arrows/index.yaml` is empty ([AD-170](../../backlog/tasks/ad-170%20-%20Fill-in-the-arrow-overlay-docs-arrows-index-yaml-with-the-repo-s-segments.md)).

Related: [the LID feedback page](lid.md) proposes `lidc` checks for decision docs (items 1 to 3), which need LID's conventions to change first.
