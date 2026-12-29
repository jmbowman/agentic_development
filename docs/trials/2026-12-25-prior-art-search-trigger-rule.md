# Trial: the prior-art-search trigger rule

- **Pre-registered:** 2026-12-25
- **Kind:** a controlled comparison ([pre-registered trials](../wiki/pre-registered-trials.md))
- **Task:** AD-558 runs the trial, once AD-557 has built the two arms. AD-559 triages the runs and records the result.

## Question

Does the always-loaded rule [`skills/prior-art-search/rules/trigger.md`](../../skills/prior-art-search/rules/trigger.md) make the `prior-art-search` skill run for a request that asks for a quick pass only, more often than the skill's description alone does, while the skill still stays quiet for four of the six kinds of request the rule exempts?

Earlier runs point that way and don't settle it. On its description alone the skill ran in 0 of 3 runs of `forced-quick-pass`, and with the rule in 3 of 3 (Evals 23 and Evals 26, [review log of 2026-12-23](../review-log/2026-12-23-prior-art-search.md)). A two-sided Fisher exact test on those counts gives p = 0.1, which three runs in each arm can't better. The two sets of runs were also made on different days and Claude Code versions (2.1.356 and 2.1.357), and nothing was written down beforehand. None of those runs is counted here.

The quick-pass request is the only one tested for an effect. For the other two requests that should start the skill (`trigger-new-tool` and `trigger-exists-question`), the description alone already started it in every run of Evals 23, so they have no room to show one.

## Arms

| Arm | Case | The system prompt |
|---|---|---|
| Baseline: without the rule | `evals/trigger-rule/quick-pass-without-rule` | The runner's own, with nothing appended |
| Change: with the rule | `evals/trigger-rule/quick-pass-with-rule` | The same, with the rule appended under the header a session shows for a rule file, word for word as `evals/prior-art-search/forced-quick-pass` appends it |

Both cases are copies of `evals/prior-art-search/forced-quick-pass` as it stands at the commit the trial runs on: the same prompt text, `max_turns`, `timeout_seconds`, `allowed_tools` and graders, tagged `trigger-rule` and `online`. The baseline case has no `append_system_prompt` key, and nothing else differs between the two. A test holds them to that, and holds the rule arm's copy of the rule to the rule file (AD-557).

Held fixed in every batch:

- **The model under test and the judge:** the one model that the commands in [the evals README](../../evals/README.md) pin on the day of the runs, `claude-sonnet-5-5` as this is written.
- **The Claude Code version,** recorded before each batch and not updated between them.
- **The commit,** with a clean working tree, since the eval task copies uncommitted edits into the plugin it runs.
- **The tools granted:** the evals README's online grants for the experiment, and its offline grants for the opposite case.
- **The plugin:** loaded in both arms, with no baseline arm of the runner's (`--ablation none`), since without the plugin the rule names a skill that isn't there.

## Cases

| Case | Arms | Tests |
|---|---|---|
| The quick-pass request (`quick-pass-without-rule`, `quick-pass-with-rule`) | Both | The effect: the skill should run |
| `evals/prior-art-search/no-trigger-bug-fix` | With the rule | The opposite case: the skill must not run for a bug fix |
| `evals/prior-art-search/no-trigger-chosen-tool` | With the rule | The opposite case: help with a tool already chosen |
| `evals/prior-art-search/no-trigger-existing-dependency` | With the rule | The opposite case: a dependency the repo already uses |
| `evals/prior-art-search/no-trigger-report-named-work` | With the rule | The opposite case: work that a report from the skill named |

The four opposite cases already carry the rule in their system prompt, and run as they stand. They have no arm without the rule: the question for them is whether the skill stays quiet with the rule in place.

## Metric

**Primary, for the effect:** whether the run made a `Skill` tool call that names `prior-art-search`, read from the `skill-fired` grader. It is a `tool_used` grader over the trace, so no judge is involved.

**Primary, for the opposite case:** whether the run made no such call, read from each case's `skill-not-fired` grader, also a `tool_used` grader.

**Secondary, reported and not ruled on:** the `unaudited` grader's passes in each arm (an `llm` grader: the reply runs only a quick pass and labels a verdict it couldn't reach), the other graders of the four opposite cases, and each batch's cost and time as the runner reports them.

## Repetitions

Ten runs in each cell, in two batches of five: 20 runs of the quick-pass request and 40 of the opposite case, 60 in all. Batch 1 runs both arms of the experiment and then the four opposite cases; batch 2 repeats it, on the same day. No run is added once results are in, apart from the re-runs named below.

By [the guide's table](../wiki/pre-registered-trials.md#what-small-counts-can-show), ten runs in each arm reach the test's threshold in 96% of trials if the rule lifts the skill's rate of running from 10% to 90%, in 64% if from 20% to 80%, and in 24% if from 30% to 70%. A null here would therefore leave a lift as large as 20% to 80% open.

At Evals 26's average cost for a run ($6.77 for 24 runs, of these cases and three more) the trial costs about $17.

## Noise bar

Each arm of the experiment runs in both batches, so each has an A/A gap: the difference between its two batches in the number of runs, out of five, in which the skill ran. The noise bar is the larger of the two gaps, as a share of five runs.

The A/A check compares each arm's two batches with the two-sided Fisher exact test. It fails when p is below 0.05, which five runs against five reach only at 0 against 4, 0 against 5, or 1 against 5 (either way round).

The opposite case has no A/A gap to compute unless the skill fires in it, and the rule below covers that.

## Keep-or-drop rule

The test is the two-sided Fisher exact test between the two arms' pooled counts, with a threshold of p below 0.05. Write *w* for the runs, out of 10, in which the skill ran without the rule, and *r* for the runs in which it ran with it. Ten runs against ten reach the threshold at *w* = 0 and *r* of 5 or more, 1 and 7 or more, 2 and 8 or more, 3 and 9 or more, or 4 or 5 and 10.

**The effect.** The first row that applies gives the outcome.

| Outcome | What it shows | Recommendation |
|---|---|---|
| **A/A check failed,** and failed again after the one re-run | Something other than the rule is moving the result | No ruling. The trial stops until the cause is found |
| **Effect shown:** *r* is above *w*, p is below 0.05, and (*r* − *w*) / 10 is above the noise bar | With the rule in its system prompt, an agent runs the skill for a quick-pass request more often than on the description alone, by more than chance and noise explain | Keep the rule |
| **Reversed:** *w* is above *r*, p is below 0.05, and (*w* − *r*) / 10 is above the noise bar | The rule makes the skill run less often for this request | Drop the rule's sentence on the quick pass, or change it |
| **Null, both arms low:** *w* and *r* are both 4 or less | Nothing is shown for the rule. Even with it, the skill ran in fewer than half the runs | Change the rule's wording, or where it loads |
| **Null, both arms high:** *w* and *r* are both 6 or more | Nothing is shown for the rule on this request. The description alone now starts the skill in most runs, and the earlier 0 of 3 didn't repeat | Keep the rule for the requests this trial doesn't test, and stop saying that a quick pass needs it |
| **Null, in between:** any other counts | Inconclusive. The arms are too close for ten runs each to tell apart, or no further apart than one arm's own two batches were | No ruling. The rule stays, with no claim made for it |

**The opposite case.** Write *f* for the runs, out of 40, in which the skill ran in one of the four opposite cases.

| Outcome | What it shows | Recommendation |
|---|---|---|
| *f* = 0 | With the rule in place, the skill stayed quiet for the four exempt requests. Its rate of running where it shouldn't, averaged over the four, is probably below 7.2% (a one-sided 95% bound); for any one of them, ten quiet runs put it only below 26% | Nothing to change |
| *f* = 1 | One firing can't be told from a rare slip. That case gets five more runs, once. With no further firing, the count is 1 of 45, the rate over the four requests is probably below about 10%, and the recommendation is as for *f* = 0. With a further firing, the next row applies | As the row it leads to |
| *f* is 2 or more, or a second firing in the five further runs | The skill runs where it shouldn't with the rule in place. The trial has no arm without the rule for these cases, so it can't say that the rule is the cause; on the description alone the skill ran in 0 of 24 earlier runs of them (Evals 20 and Evals 22) | Change the rule's last sentence or the description, working from the kept traces |

The rule is shown to work, with its opposite case tested, only when the effect is shown and the opposite case ends with no firing in 40 runs or one in 45. A changed wording gets a trial of its own before anything is claimed for it. The developer rules keep, change or drop.

Whatever the outcome, the result holds for what was run:

- **One wording of one request.** Ten runs of one prompt show the effect on that prompt, not on every way of asking for a quick pass. The prompt asks whether a tool exists; no case asks for a quick pass while asking for something to be built.
- **Four of the rule's six exemptions.** No case asks for a refactor, and none runs as a subagent briefed to build a piece.
- **The rule as appended to the system prompt.** The runner loads no `.claude/` folder, so a session that loads the rule through `.claude/rules/` isn't tested.
- **The model and the Claude Code version** recorded with the batches.

## Exclusions and re-runs

- **A run counts once the runner has graded it,** whatever else happened in it (a timeout, a search that failed). Both primary graders read the trace without a judge, so no graded run is set aside for a grader's error.
- **A run the runner didn't grade** (its result has an `error` and no graders, as after a usage limit) is run again in the same batch, until the cell has its five runs there.
- **A failed A/A check** is followed by one re-run of both arms of the experiment in two new batches. The first 20 runs are then reported and not counted.
- **One firing in the opposite case** is followed by five more runs of that case, once.
- **The sandbox check** in the evals README (one run of `no-trigger-bug-fix`) may be made before batch 1. It isn't counted.

No other run is made or left out.

## Commands

Before the runs: AD-557 has built `evals/trigger-rule/` and its change is committed; the working tree is clean; the sandbox works, as [the evals README](../../evals/README.md) describes; and no other eval run is going on this machine, in any worktree, since they share one lock and a call that finds it held exits at once. If the README's commands pin another model by then, set `MODEL` to it.

Run from the repo root, in one shell, on one day:

```bash
MODEL=claude-sonnet-5-5
LOGS=tmp/trials/2026-12-25-prior-art-search-trigger-rule
export TMPDIR=~/.cache/agentic-development/eval-tmp
mkdir -p "$LOGS" "$TMPDIR"

OFFLINE=(Bash Write Edit)
ONLINE=(WebSearch WebFetch Bash Write Edit
  "WebFetch(domain:github.com)" "WebFetch(domain:api.github.com)"
  "WebFetch(domain:codeload.github.com)" "WebFetch(domain:raw.githubusercontent.com)"
  "WebFetch(domain:release-assets.githubusercontent.com)" "WebFetch(domain:pypi.org)"
  "WebFetch(domain:files.pythonhosted.org)" "WebFetch(domain:registry.npmjs.org)"
  "WebFetch(domain:crates.io)" "WebFetch(domain:static.crates.io)" "WebFetch(domain:index.crates.io)"
  "WebFetch(domain:gitlab.com)" "WebFetch(domain:codeberg.org)"
  "WebFetch(domain:api.openalex.org)" "WebFetch(domain:api.semanticscholar.org)"
  "WebFetch(domain:api.crossref.org)" "WebFetch(domain:libraries.io)"
  "WebFetch(domain:export.arxiv.org)" "WebFetch(domain:arxiv.org)" "WebFetch(domain:api.openaire.eu)"
  "WebFetch(domain:zenodo.org)" "WebFetch(domain:huggingface.co)" "WebFetch(domain:www.ebi.ac.uk)"
  "WebFetch(domain:papers.cool)" "WebFetch(domain:packages.ecosyste.ms)"
  "WebFetch(domain:formulae.brew.sh)" "WebFetch(domain:registry.modelcontextprotocol.io)"
  "WebFetch(domain:skills.sh)")

batch() {
  log="$LOGS/batch-$1.log"
  { date -u +%FT%TZ; claude --version; git rev-parse HEAD; git status --short; } | tee "$log"
  # Both arms of the experiment, five runs each.
  mise run eval -- --eval-dir evals/trigger-rule --ablation none --runs 5 --scaffold --keep-temp \
    --model "$MODEL" --judge-model "$MODEL" --allow-tools "${ONLINE[@]}" 2>&1 | tee -a "$log"
  # The opposite case, five runs of each of the four cases.
  for name in no-trigger-bug-fix no-trigger-chosen-tool no-trigger-existing-dependency \
      no-trigger-report-named-work; do
    mise run eval -- --eval-dir evals/prior-art-search --case "$name" --ablation none --runs 5 \
      --scaffold --keep-temp --model "$MODEL" --judge-model "$MODEL" \
      --allow-tools "${OFFLINE[@]}" 2>&1 | tee -a "$log"
  done
}

batch 1
```

When `batch 1` ends, check it before going on: its log has no line that starts `eval:` (the eval task's own errors, a held lock among them), and each of its six cells has five graded runs. Make any re-run of an ungraded run now, with the first command below. Then run `batch 2` in the same shell, and check it the same way.

Each log should open with the same Claude Code version and commit, and no line from `git status`. Each runner call writes its own folder under the suite's `results/`; the counts are read from each folder's `aggregate-result.json`, as the evals README describes, which also says how to tell a run that was never graded.

The re-runs that *Exclusions and re-runs* allows, in the same shell, or in a new one after the block's lines above `batch()`:

```bash
# A run the runner didn't grade: the missing runs of its case, appended to its batch's log.
# Here one run of quick-pass-with-rule in batch 1. An opposite case takes
# --eval-dir evals/prior-art-search and "${OFFLINE[@]}".
mise run eval -- --eval-dir evals/trigger-rule --case quick-pass-with-rule --ablation none --runs 1 \
  --scaffold --keep-temp --model "$MODEL" --judge-model "$MODEL" --allow-tools "${ONLINE[@]}" \
  2>&1 | tee -a "$LOGS/batch-1.log"

# A failed A/A check: both arms of the experiment again, in two new batches.
# Check the first log, as for a batch, before `rerun 2`.
rerun() {
  log="$LOGS/rerun-batch-$1.log"
  { date -u +%FT%TZ; claude --version; git rev-parse HEAD; git status --short; } | tee "$log"
  mise run eval -- --eval-dir evals/trigger-rule --ablation none --runs 5 --scaffold --keep-temp \
    --model "$MODEL" --judge-model "$MODEL" --allow-tools "${ONLINE[@]}" 2>&1 | tee -a "$log"
}
rerun 1
rerun 2

# One firing in the opposite case: five more runs of the case that fired, here no-trigger-bug-fix.
log="$LOGS/opposite-rerun.log"
{ date -u +%FT%TZ; claude --version; git rev-parse HEAD; git status --short; } | tee "$log"
mise run eval -- --eval-dir evals/prior-art-search --case no-trigger-bug-fix --ablation none --runs 5 \
  --scaffold --keep-temp --model "$MODEL" --judge-model "$MODEL" --allow-tools "${OFFLINE[@]}" \
  2>&1 | tee -a "$log"
```

To compute the p-value between the arms, give each arm's runs in which the skill ran and didn't. For 1 of 10 without the rule and 9 of 10 with it:

```bash
uv run --no-project --with scipy==1.18.1 python -c \
  "from scipy.stats import fisher_exact; print(fisher_exact([[1, 9], [9, 1]]).pvalue)"
```

## Deviations

None yet: not run.

## Results

Not run yet.

## Outcome

Still testing: pre-registered, not yet run.
