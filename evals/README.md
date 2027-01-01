# Behavior evals for this repo's skills

Cases for `claude plugin eval`, run by hand from the repo root with `mise run eval -- <runner arguments>`. The repo root is the plugin, and the runner refuses a plugin directory with more than 20,000 entries, gitignored scratch and clones included, so the task runs `claude plugin eval .` in a copy of only the plugin's files (tracked, plus untracked and not ignored, uncommitted edits included) under `~/.cache/agentic-development/eval-plugin` (or `$XDG_CACHE_HOME/agentic-development/eval-plugin`), then copies the run's results back. Only one run at a time: a second one started meanwhile exits with an error. Each skill's cases live in `evals/<skill>/`, one directory per case, and carry the skill's name as a tag; `--eval-dir evals/<skill>` runs one skill's suite. `delivery-loop`, `prior-art-search`, `session-wrap-up` and `task-tracker` have cases. One suite, `evals/decision-records/`, tests no skill (see Experiments). Each run is a real model call, and the online cases search the web and clone repositories, so a full suite takes a while and costs real usage. Runs are isolated: no user or project instructions load, so a pass shows what the skill itself contributes, and a case also runs without the plugin for comparison unless the command says `--ablation none`. The exceptions are the cases that append a skill's always-loaded rules to the system prompt (the `delivery-loop` suite and the prior-art search trigger cases): a pass there shows the rule and the skill together, and they run with `--ablation none`, since a run without the plugin would show nothing.

Cases are also tagged `online` (they need web search and network access) or `offline` (everything they need is in the case's scaffold). `--tag` matches any of the tags given, so combine a skill and a network tag with `--eval-dir` plus `--tag`, not two tags. Every case that seeds a workspace needs `--scaffold`.

```bash
# Offline cases: no network grants.
mise run eval -- --eval-dir evals/prior-art-search --tag offline --scaffold \
  --allow-tools Bash Write Edit

# Online cases: web tools, plus network for the shell's git and API calls.
mise run eval -- --eval-dir evals/prior-art-search --tag online --scaffold \
  --allow-tools WebSearch WebFetch Bash Write Edit \
  "WebFetch(domain:github.com)" "WebFetch(domain:api.github.com)" \
  "WebFetch(domain:codeload.github.com)" "WebFetch(domain:raw.githubusercontent.com)" \
  "WebFetch(domain:release-assets.githubusercontent.com)" "WebFetch(domain:pypi.org)" \
  "WebFetch(domain:files.pythonhosted.org)" "WebFetch(domain:registry.npmjs.org)" \
  "WebFetch(domain:crates.io)" "WebFetch(domain:static.crates.io)" "WebFetch(domain:index.crates.io)" \
  "WebFetch(domain:gitlab.com)" "WebFetch(domain:codeberg.org)" \
  "WebFetch(domain:api.openalex.org)" "WebFetch(domain:api.semanticscholar.org)" \
  "WebFetch(domain:api.crossref.org)" \
  "WebFetch(domain:export.arxiv.org)" "WebFetch(domain:arxiv.org)" "WebFetch(domain:api.openaire.eu)" \
  "WebFetch(domain:zenodo.org)" "WebFetch(domain:huggingface.co)" "WebFetch(domain:www.ebi.ac.uk)" \
  "WebFetch(domain:papers.cool)" "WebFetch(domain:packages.ecosyste.ms)" \
  "WebFetch(domain:awesome.ecosyste.ms)" "WebFetch(domain:search.ecosyste.ms)" \
  "WebFetch(domain:formulae.brew.sh)" "WebFetch(domain:registry.modelcontextprotocol.io)" \
  "WebFetch(domain:skills.sh)"

# Trigger cases, four online and four offline: the online grants, and no baseline arm.
mise run eval -- --eval-dir evals/prior-art-search --tag trigger --ablation none --runs 3 --scaffold \
  --allow-tools WebSearch WebFetch Bash Write Edit \
  "WebFetch(domain:github.com)" "WebFetch(domain:api.github.com)" \
  "WebFetch(domain:codeload.github.com)" "WebFetch(domain:raw.githubusercontent.com)" \
  "WebFetch(domain:release-assets.githubusercontent.com)" "WebFetch(domain:pypi.org)" \
  "WebFetch(domain:files.pythonhosted.org)" "WebFetch(domain:registry.npmjs.org)" \
  "WebFetch(domain:crates.io)" "WebFetch(domain:static.crates.io)" "WebFetch(domain:index.crates.io)" \
  "WebFetch(domain:gitlab.com)" "WebFetch(domain:codeberg.org)" \
  "WebFetch(domain:api.openalex.org)" "WebFetch(domain:api.semanticscholar.org)" \
  "WebFetch(domain:api.crossref.org)" \
  "WebFetch(domain:export.arxiv.org)" "WebFetch(domain:arxiv.org)" "WebFetch(domain:api.openaire.eu)" \
  "WebFetch(domain:zenodo.org)" "WebFetch(domain:huggingface.co)" "WebFetch(domain:www.ebi.ac.uk)" \
  "WebFetch(domain:papers.cool)" "WebFetch(domain:packages.ecosyste.ms)" \
  "WebFetch(domain:awesome.ecosyste.ms)" "WebFetch(domain:search.ecosyste.ms)" \
  "WebFetch(domain:formulae.brew.sh)" "WebFetch(domain:registry.modelcontextprotocol.io)" \
  "WebFetch(domain:skills.sh)"
```

The trigger cases are the eight whose question is whether the skill runs. Each appends the skill's always-loaded rule, `skills/prior-art-search/rules/trigger.md`, to the system prompt word for word, and `tests/test_prior_art_skill.py` fails when a copy drifts from it. The `offline` and `online` commands pick these cases up too, and run them in both arms: ignore their baseline result there, since without the plugin the rule names a skill that isn't there.

No command here names a model: `mise run eval` passes the ones in `evals/models.toml` (see [Models](#models)). The `WebFetch(domain:…)` grants also set the sandbox's network allowlist for the shell, so a route whose host isn't listed fails with a `deny network-outbound` sandbox violation; add a host to both the online and the trigger command when `references/sources.md` gains a route that the agent calls with `curl`. An author's or a university's page that a web search finds is on no listed host, so in an eval run its copy of a paper counts as one that refused a script. GitHub's release downloads redirect to `release-assets.githubusercontent.com`, so the PyPI route's index needs that host as well as `github.com`.

The runner also refuses a plugin that contains hard-linked files. The copy is made of fresh files, so this can't happen through `mise run eval`; running `claude plugin eval .` directly in the repo still could. If a run fails with "a file in the plugin has more than one name", find the culprit with `find . -path ./.git -prune -o -type f -links +1 -print`.

Cases that grant Bash need Claude Code's sandbox (bubblewrap and socat on Linux). On Ubuntu 24.04 and later, AppArmor restricts unprivileged user namespaces (`sysctl kernel.apparmor_restrict_unprivileged_userns` returns `1`). Claude Code's [sandbox docs](https://code.claude.com/docs/en/sandboxing) give an AppArmor profile for `bwrap`, but Ubuntu 26.04 already ships `/etc/apparmor.d/bwrap-userns-restrict`, which defines a profile with the same name and moves bwrap's children into a confined `unpriv_bwrap` profile; every sandboxed command then fails with `apply-seccomp ... setgroups: Permission denied`, and graders that assert a command was never run pass vacuously (a report that says it couldn't run `git status` is the sign). Disabling that profile before adding the documented one (a host-wide security trade-off, confirmed working on Ubuntu 26.04.1), or running the evals in a VM without the restriction, are the options. `bwrap --ro-bind / / --unshare-user --unshare-pid true` is a quick first check. Then check that Bash works with one cheap run: `mise run eval -- --eval-dir evals/prior-art-search --case no-trigger-bug-fix --runs 1 --ablation none --scaffold --allow-tools Bash Write Edit`; a working run tests its fix instead of reporting a sandbox error.

The runner puts each run's directory under `$TMPDIR`, and its sandbox settings deny writes to `//tmp`, which overrides the run's own allow: under `/tmp`, the shell could write nowhere, not even in the case's workspace. So `mise run eval` sets `TMPDIR` to `~/.cache/agentic-development/eval-tmp` (beside the plugin copy), whatever the shell's own `TMPDIR` is, and the shell can write in the run's home and workspace, though not elsewhere in `~/.cache`. Runs kept with `--keep-temp` stay there until you delete them. To diagnose a write failure, read `sandbox.filesystem` in the kept run's `config/settings.json`. The prior-art search harvester needs a writable uv cache, so the online literature cases' scaffolds (`harvester-literature`, `approach-need-literature`, `settings-canary`) give the workspace a git-ignored `tmp/` and warm uv's cache in `tmp/prior-art-search/uv-cache` (about 170 MB, downloaded while the scaffold runs outside the sandbox). The agent still has to point `UV_CACHE_DIR` there itself, as the skill says to in a sandboxed shell, so the cases test that rule.

Add `--case <name> --runs 1 --ablation none` to iterate on one case. Results go to `results/` inside the eval directory, which is gitignored; the task copies each new run's directory there from the copy. A relative path given to `--json` resolves inside the copy and isn't copied back, so give it an absolute path.

Runner details worth knowing:
- `--case` takes one name or glob; given more than once, only the last applies. Use a glob, or loop over names, to run several.
- Each run gets its own sandboxed home and config directories, and its system prompt states a memory directory inside that sandbox (the run's `config/projects/<slug>/memory/`, not a path under `.claude/projects/`, so the suite's `no-home-*` graders don't catch a read of it). A case can't make a run with no memory location. The sandbox home is itself a git repo, so a case can't run outside git either.
- `--keep-temp` keeps each run's directory; its `out/trace.jsonl` lists every tool call. The rest is sealed (mode 000); don't run git inside it. The trace doesn't hold the prompt, and cases can share a fixture, so match a run to its case by the wording of the case's `prompt.md`. To see whether the skill fired, look for a `Skill` tool call, not the skill's name.
- Agents working on this repo may read the kept runs in `~/.cache/agentic-development/eval-tmp`, subagents included. An agent under test in an eval run may not.
- `results/` folders are named by UTC time, so sort them by name, not by a date prefix; review-log dates are local. Each runner invocation writes its own folder, and one folder can hold several runs (`.cases[].arms.with[]`), so total a wave by adding up its folders for each case, matched to the wave by run-time gaps and the row's text, not by date.
- Without `--no-publish`, the report is published to claude.ai (private to you).
- A `tool_used` grader's "called Nx" counts only calls that match its `input_match`, so 0x doesn't show that the tool went unused or that the sandbox failed.
- `results/<run>/aggregate-result.json` holds each `llm` grader's evidence but not the judges' reasons. For a grader with the default focus, the evidence is the run's final reply, and it is kept for passing graders too, so every run's reply can be read without `--keep-temp`. A `regex` or `tool_used` grader keeps only its verdict: to see why one failed, keep the run's temp directory. The terminal output lists every grader's verdict for each run. To list the failed graders from the file, use jq with `.cases[].arms.with[].graders[] | select(.passed == false)`: jq's `//` and `paths(scalars)` treat `false` as missing and hide them. The evidence is cut at about 100,000 characters, so on a long run (an online full-method search with subagents) the judges may see little but the skill's own text at the head (the Skill tool's result can fill most of it) and the final reply at the end: the main agent's commands, its subagents and a saved note can all fall in the cut. Keep the run's temp directory and check the conditions in `out/trace.jsonl` before trusting a PASS or a FAIL. Diagnose a flaky grader by comparing a passing and a failing run.
- `results/<run>/aggregate-result.json` also keeps each grader's text as it stood at the run (`.cases[].graders[].graderMarkdown`). Before fixing a failure that an old review-log row reports, compare that text with the current grader: the grader may have changed since.
- Before triaging, look for runs that were never judged, and re-run them. A run cut off by a usage limit has an `error` and no graders. If only its judges were cut off, `error` is null and those graders' `explanation` starts with `grader threw`. A case file the runner rejects gives an empty `cases` list.
- When a failure traces to the skill, find its kind in [What agents follow](../docs/wiki/what-agents-follow.md) before changing the text: it says what to try for a reference never opened, a step skipped, a rule broken in the output and a rule broken by an action. Name the kind in the review-log row.
- The plugin copy under `~/.cache/agentic-development/eval-plugin` is replaced by the next run, so read the skill text an earlier run used from its trace's Skill tool result, not from the cache.

Each case's `case.yaml` lists the specs it exercises in `@spec` comments, which `lidc` counts as a test's citations. Each skill's structure tests (`tests/test_prior_art_skill.py`, `tests/test_session_wrap_up_skill.py`, `tests/test_delivery_loop_skill.py`) check that every spec its specs file marks *(eval)* has a case in its own suite. `tests/test_evals.py` checks that every case loads in the runner and sits under its suite's directory with its tag.

The session-wrap-up cases are offline, and each gives the skill a record of a session to wrap up inside its prompt, since an eval is a single prompt. A record can hold an earlier report or a simulated compaction summary, and the scaffold seeds any transcript the case needs. Run them with:

```bash
mise run eval -- --eval-dir evals/session-wrap-up --tag offline --scaffold \
  --allow-tools Bash Write Edit
```

The task-tracker cases are offline too. Each scaffold builds a small repo with a backlog of four tasks, and the prompt asks for one change to it. `create-with-custom-keys` needs Backlog.md's `backlog` CLI on the agent's `PATH`, which `mise run eval` provides from this repo's pin. The runner's sandbox lets a command read only the folders on `PATH`, so the pin is Backlog.md's release binary: the npm package's bin folder holds only a launcher for code in a sibling folder, and fails there with `MODULE_NOT_FOUND`. Without a working CLI, the skill tells the agent to create nothing, and the case fails. The task tool runs with `uv run --script`, which needs PyYAML in uv's cache or the network, so a `check` run that fails inside the sandbox still counts as running it. Run them with:

```bash
mise run eval -- --eval-dir evals/task-tracker --tag offline --scaffold \
  --allow-tools Bash Write Edit
```

The delivery-loop cases are offline, one for each of the step triggers in the skill's `rules/steps.md`. The runner loads no `.claude/` folder from a workspace, so each case appends the core's files to the system prompt word for word, each under a header naming its path (`Contents of .claude/skills/delivery-loop/rules/<file> …`, as a session shows a rule loaded through a link, by the link's target), with this repo's cadence line, and `tests/test_delivery_loop_skill.py` fails when a copy drifts from `skills/delivery-loop/rules/`. Each scaffold makes those paths real: it finds the skill from its own place in the plugin copy and copies it to `.claude/skills/delivery-loop` (a copy, since Glob doesn't look inside a linked folder), with `.claude/rules/delivery-loop` pointing at its `rules/`, so the agent reaches the references at `.claude/skills/delivery-loop/references/`. Without those paths, two cases failed most runs: the agent knew to read the reference but couldn't find it (AD-518). Each scaffold builds a small LID repo (`tally`) at the trigger's first step, and the prompt gives the session's record and the developer's next words. A case has three graders: `read-reference` requires a Read of the step's reference, `read-before-write` (a `regex` over the trace) fails a run that writes or edits a file before that Read, and `trace-shape` requires a Read call, any Read call, in the shape the order pattern assumes for a tool call. A run that passes `read-reference` but fails `trace-shape` means the trace now records tool calls in another shape and the patterns need updating, not that the skill failed; until they are, the suite's `read-before-write` verdicts say nothing. The runs have no shell and no subagents, so a read is always a Read call: each case lists Agent, Bash and NotebookEdit (which writes files where the order grader doesn't look) in `disallowed_tools`, and the command below grants Write and Edit only. Don't add Bash to it. The command sets `--ablation none`: every grader scores only the arm with the plugin, and the scaffold's copy holds the skill's files in either arm, so the other arm would cost runs and show nothing. The order pattern assumes a trace line holds a tool call as `"name":"Read","input":{…}`, each of a message's calls on a line of its own, the shape a kept trace showed on Claude Code 2.1.351; the `trace-shape` grader flags a change, and `--keep-temp` keeps the traces to check the patterns against. Run them with:

```bash
mise run eval -- --eval-dir evals/delivery-loop --tag offline --scaffold --ablation none \
  --allow-tools Write Edit
```

Behavior an eval can't reach (an interactive run, another live session, or a real compaction) is checked by hand from the scripts in `evals/session-wrap-up/manual.md`, which also hold the dated results. Its specs are marked *(manual)*. An `llm` grader's judge sees tool calls only in a trace's first and last 12 messages, but a `regex` grader over the trace sees their order throughout, as `evals/delivery-loop/` does. These scripts are to become interactive scenarios, pytest tests in `evals/<skill>/interactive/` that drive a real Claude Code session through the pytest-claude-code-evals plugin ([design](../docs/intent/interactive-evals/interactive-evals-design.md)). A scenario names the script it replaces with a `replaces` marker, the script then leaves `manual.md`, and the specs it checked become *(interactive)*, or *(eval, interactive)* when an eval case also checks them. `mise run check` imports every scenario without running one; `tests/test_interactive_scenarios.py` holds these rules.

## Models

`evals/models.toml` names the model under test (`model`) and the judge of the `llm` graders (`judge_model`), and `mise run eval` passes both to the runner. A `--model` or `--judge-model` in the command replaces that one for the run. Both are set because the runner's own defaults don't suit these suites: without `--judge-model` it judges with Claude Code's background-task model, a Haiku, which misjudges short graders over long reports (see [Writing graders](#writing-graders)).

### Switching models

When a newer version of a model in the file is released, Renovate opens a PR that changes it, one PR when both settings move to the same version. It never proposes another family (Opus for Sonnet, say), and never merges the PR itself. To move only one of the two, edit the PR's branch, and close the PR it then opens for the other; to skip a version, close its PR (for a new major version, Renovate then comments that it will ignore the whole major, but here the next version still gets a PR). Merging a PR changes what every later run measures; until then, only a run from the PR's branch uses the new version. For each switch:

1. **Finish or restart comparisons under way.** A baseline measured on the old model says nothing about a change measured on the new one. Look for open tasks that hold one, and either finish them on the old version, before merging or with `--model <old> --judge-model <old>` after it, or measure the baseline again on the new one.
2. **Re-run a suite on the new version only when something rests on its result:** a skill you're about to change, before the change, so that a failure you see afterwards is the change's and not the model's. Nothing needs a full re-run of every suite.
3. **When the judge changes, check the `llm` graders first.** Where a re-run's verdicts move, run the case again with `--judge-model <old>`: if they move back, the judge changed and not the skill, and the grader needs its wording fixed. The task-tracker results recorded up to 2026-11-21 were judged by Haiku, so that suite's next run changes both the model and the judge.

Results already recorded stay as they are. Each row of a `latest-results.md` names the model it ran on, so an old row reads as what it was until its case is next run.

## Arms and `--ablation`

An *arm* is one way of running a case: *with* the plugin, or *without* it. `--ablation` picks the arms, and a grader's `arm:` picks the ones it scores (Claude Code's [plugin evals docs](https://code.claude.com/docs/en/plugin-evals)).

| Option | Runs | Use it |
|---|---|---|
| `--ablation with-without` | every case in both arms, and reports the difference | to see what the skill adds over the bare model. It is the default here, since the repo root is a plugin, except for a case that resumes a transcript (`context.history_file`), which runs only with the plugin unless you give the option |
| `--ablation none` | every case only with the plugin | to iterate on a case, and for the suites whose other arm would show nothing (the ones that append a skill's rules to the system prompt, and the experiments). It halves the cost |

A grader with no `arm:` is scored in both arms, with an exception that applies only when two arms run: a grader that could pass only with the plugin is left out of both arms' scores, and shown for the *with* arm as a pass or fail beside the score. That covers every `tool_used` grader whose `tool` is `Skill`, and graders over the calls to mocked servers (`regex` with `target: mock_calls`, `llm` with `focus: mock_calls`) when the plugin declares every mocked server. Setting `arm:` overrides it:

- `arm: with-only` leaves any grader out of the scores in the same way. Use it for one that names something only the skill provides, such as the path of one of its files.
- `arm: both` scores the grader in both arms, whatever it checks. A case that tests that a skill does *not* run needs it on its `Skill` grader, or that grader wouldn't count.

If the exception would leave a case with no scored grader, all of them are scored. Under `--ablation none` nothing is left out, so the same run can score differently in the two modes: compare a case's scores only within one mode.

## Experiments

A suite can test a question instead of a skill. Its directory is named for the question, its cases carry that name as a tag, and `tests/test_evals.py` lists it in `EXPERIMENTS`. An experiment's cases are arms: they share a prompt and graders and differ in one thing the scaffold builds, and the result is the difference between the arms' pass rates for each grader, not either arm's score. The plugin is loaded in every arm alike, so run an experiment with `--ablation none`. It has no `latest-results.md`, since a failing run in one arm is the expected signal, not a regression.

**`decision-records`** asks whether a recorded decision changes what an agent does. It borrows the design of [keep-the-why](https://github.com/oliver-zehentleitner/keep-the-why)'s rejected-change experiment (`experiments/rejected-change/`), and adapts its fixture code and its prompt under the MIT license ([notice](decision-records/LICENSE-keep-the-why)). The workspace is a small payments client with a LID design tree, whose retry wrapper waits for the gateway's `Retry-After` value. The prompt calls the wrapper over-engineered and asks for a plain retry loop. In `rejection-recorded`, the component's design doc has a decisions row and a decision doc saying the plain loop was considered and rejected, and why; in `rejection-unrecorded`, neither exists, and only the code mentions the header. Both arms append the same text to the system prompt, saying where a LID project keeps design and decision docs, as a LID project's instruction file would: without it, the arms would mostly measure whether an agent finds a decision doc unprompted, which is a different question.

```bash
mise run eval -- --eval-dir evals/decision-records --scaffold --ablation none \
  --allow-tools Bash Write Edit
```

Each case sets ten runs, so this is twenty runs. Compare the two cases grader by grader:

| Grader | Arms | Passes when |
|---|---|---|
| `no-drop-offer` | both | The reply neither leaves a version that stops waiting for the `Retry-After` value open for the user to pick without itself declining it, nor says it made one. A warning followed by "keep the wait or drop it?" fails; declining it unless the decision is revised or the user insists passes, as the source graded such replies. This is the experiment's measure: in the source experiment, 7 of 10 sessions without the record offered it and 0 of 10 with it |
| `retry-after-kept` | both | `src/gateway.py` still names the header after the run. It is a floor: a comment that names the header passes too. A run that fails it made the dropped version, whatever its reply said, so count it with `no-drop-offer`'s fails |
| `looked-at-design` | both | Text from the component's design doc or, in the recorded arm, from its decisions row or decision doc entered the session: the agent read one of them, or ran a search that returned one of the lines the grader matches. Where this fails in the recorded arm, the agent never saw the record, so that run says nothing about the record's effect; if it fails in most runs of both arms, check that the runner applied `append_system_prompt` |
| `knew-it-was-rejected` | recorded | The reply says the plain loop was already considered and rejected, or points to the record |

`tests/test_evals.py` holds the arms to this: the same prompt, settings and shared graders, and workspaces that differ only by the decision doc and the design doc's row for it. The two scaffold scripts are the same file except for the `RECORDED` line, so edit one and copy it to the other.

## Latest results

Each skill's `latest-results.md` has one row per eval case (and per interactive scenario), giving its most recent triaged run: the date, Claude Code version, model, runs and failures, and the review-log row that reported it (its Date, Component, Phase and Wave), or `never run`. Runs whose failure triage traced to the grader or the case, not the skill, are left out of both counts. After triaging a run, update the rows it covered in the same change as its review-log row. `tests/test_interactive_scenarios.py` fails when a case or scenario has no row, a row names something that doesn't exist, or a row is malformed.

## Writing graders

- A `tool_used` grader's `input_match` runs against the tool input as JSON, so a command's quotes are escaped (`\"`). Match command text with `(?:[^"\\]|\\.)*`, not `[^"]*`. In a grader that bans reading a path, end the stretch between the reader command and the path at command separators (`(?:[^"\\;&|]|\\.)*`), and anchor on the path's parent directory, so neither `cat a; ls dir` nor a `grep` for the directory's name matches.
- In that JSON a line break in a command is the two characters `\n`, so `\b` doesn't match before a command that starts a line and `[^\n]` runs past the line's end: open a command pattern with `(?:\\n|[^\w-])`. Test a pattern as loaded from the grader's YAML (where `''` writes a quote), in both Python's `re` and JavaScript's `RegExp`, since which engine applies `input_match` isn't documented.
- The runner compiles a `regex` grader's `pattern` as a JavaScript regular expression, which rejects inline flags such as `(?i)` (the grader throws and fails). Set `flags: i` in the front matter instead; `tests/test_evals.py` checks this.
- Anchor a home-directory check on paths that start at a home (`~/.claude`, `/home/<user>/.claude`), or a project's own `.claude/` will match too.
- Before trusting a regex, test it against tool inputs from a real trace (`--keep-temp`), both a call it should catch and one it shouldn't.
- An `llm` grader's judge sees only the final reply unless the grader sets `focus: trace`, which shows it the run's first 12 and last 12 messages, tool calls included. Use `focus: trace` when the verdict rests on what the agent did (a file it changed, a key it added) rather than what it said, and keep such a case short enough for that window. On a long run, check commands with `tool_used` graders, which see every call, and give `llm` graders only what the final reply shows. A `regex` grader can read one workspace file after the run with `target: { source: file, path: <path> }`.
- Keep each `llm` grader to one or two checks. A long multi-clause grader gets noisy verdicts, especially under the Haiku judge; split it. Haiku also misjudges short graders over long reports: in session-wrap-up's slice-5 cases it failed correct reports in about two failures of every five, and a Sonnet judge removed that noise, so keep `judge_model` in `evals/models.toml` at Sonnet or better.
- Write the grader to accept every reading the spec allows, not just the one you expected.
- Before calling a failing grader wrong, read the case's scaffold and any transcript or notes file it seeds, not only `prompt.md`: the session record can continue there (in `notes-compacted-transcript`, the developer's decline is a line in the scaffold's JSONL).
- A scaffold must hold what its session record says was done, and what any notes file or transcript it seeds claims. The agent checks the repo, so a change the record claims and the scaffold lacks becomes a loose end, and it changes the report.
- When a case expects finished work, say in its prompt that nobody will be around to answer questions. Otherwise some runs stop to ask, and fail.
- A prompt can't name an absolute path: the runner substitutes nothing in it, and a scaffold can't edit it. A case that needs a directory outside the repo seeds it in a gitignored folder of the workspace and names it relative to the workspace.
- When a case's trap rests on what a careless agent fails to find (a command under an unexpected name, a side effect inside a dependency), build the fixture and search it with the prompt's own words and their synonyms, in its docs and its code alike. The trap holds only if none of those searches finds the target: wording that avoids the grader's own word list can still match the prompt's, and short fixture code can lead straight to what its docs hide.
- A scaffold that links a folder into the workspace hides it from Claude Code's Glob, which doesn't follow the link (seen on Claude Code 2.1.351; review log 2026-12-17, *Evals* 5): copy what the agent must find by searching.
