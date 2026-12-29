# Pre-registered trials

How to test whether a change to the process or to a skill works. Write down what will be run and how it will be judged before running anything, measure how much two runs of the same thing differ, and report the result whatever it is. Each trial's record is a dated file in `docs/trials/`, started from [the template](../trials/template.md); a [trial by adoption](#two-kinds-of-trial) keeps its record elsewhere.

The method is borrowed from three projects. [agentops](https://github.com/boshu2/agentops) writes its decision rules before its runs and takes a noise bar from runs that compare a skill with itself. [musthold](https://github.com/RachidChabane/musthold) freezes each protocol, with its decision table, before any data, and reports an inconclusive result as inconclusive. [tamperward](https://github.com/hamsasoftware/tamperward) keeps a ledger of deviations, and published the round in which its own effect failed to replicate. The process synthesis describes all three under [evaluating the process itself](../prior-art/2026-11-10-agentic-development-process-synthesis.md#15-evaluating-the-process-itself) and turns them into the steps under [what to measure](../prior-art/2026-11-10-agentic-development-process-synthesis.md#what-to-measure).

## When to run one

A trial is worth its cost when a doc is about to say that a change works and something will be built on that claim: a rule that every session loads, a step added to a skill, a procedure that other repos will receive.

An ordinary eval run needs none. It checks a skill against its specs, and its result goes in [the review log](../review-log/README.md) as before. A before-and-after over a few such runs is still worth recording, but be plain about what it shows:

| Evidence | What it shows |
|---|---|
| Runs before the change and runs after, not pre-registered | The change did better in the runs tried. A few runs can't rule out chance (0 of 3 against 3 of 3 gives p = 0.1). More runs can (0 of 9 against 7 of 9 gives p = 0.002), but the two sets ran at different times, nothing shows how far two runs of the same thing would have differed, and nothing was fixed before the result was seen |
| A pre-registered trial that meets its keep-or-drop rule | The change beat its baseline here by more than chance and noise explain, on the cases, the model and the Claude Code version the trial names |
| The same, with its opposite case | Also that the change left alone what it should leave alone, as far as the opposite case's runs can show |
| A pre-registered trial that doesn't meet its rule | A null: nothing is shown for the change. It is reported like any other result |

Three runs before and three after can never give more than the first row. Zero passes of 3 against 3 of 3 is as far apart as three runs get. Yet if the change did nothing and three of the six runs passed anyway, they would split that completely one time in ten (see [what small counts can show](#what-small-counts-can-show)).

## Two kinds of trial

- **A controlled comparison** runs each arm on the same cases: usually eval cases whose arms differ in one thing ([experiments](../../evals/README.md#experiments)), or slices of real work that every arm carries out. Only a controlled comparison can show that a change beat its baseline. This page, the template and `docs/trials/` are for controlled comparisons.
- **A trial by adoption** uses a procedure on the repo's next slices and judges it by a keep-or-drop rule against a baseline of earlier slices, both written down before the first slice. [The test-first decision](../decisions/test-first.md) adopted its procedure this way, in place of the three-arm comparison it weighed. No second arm runs on the same work, so there is no A/A run and no noise bar: such a trial can show harm, or none, against its rule, and can't separate the change from the differences between one slice and the next. It has no file in `docs/trials/`: the procedure's own design says where its rule, its baseline and its records are kept.

## Terms

| Term | Meaning |
|---|---|
| **Arm** | One configuration under test. The **baseline arm** is how things are without the change, and the **change arm** has it. Arms differ in one thing |
| **Case** | One task the arms are run on: an eval case, or a slice of real work |
| **Opposite case** | A case where the change should make no difference, or must not act: for a rule that makes a skill run, a request the skill isn't for |
| **Cell** | One case in one arm |
| **Run** | One execution of a cell |
| **Batch** | The runs one command starts together |
| **Metric** | What is counted in each run. The **primary metric** is the one the keep-or-drop rule reads, for the effect and for any opposite case; any other is secondary, and is reported without being ruled on |
| **A/A gap** | The difference in the primary metric between two batches of the same arm |
| **Noise bar** | The largest A/A gap in the trial. A difference between arms that is inside it is not a result |
| **Keep-or-drop rule** | A table, written before the runs, that gives every possible outcome a recommendation: keep, change or drop the change, or no ruling. The developer makes the ruling |
| **Deviation** | Any departure from the pre-registration, recorded in the trial's file with its reason |
| **Null** | A result that doesn't meet the rule's bar: the arms differ by no more than chance or noise could give |

## The steps

1. **Pre-register.** Copy [the template](../trials/template.md) to `docs/trials/<date>-<slug>.md` and fill in every section down to *Commands*. That file is committed before the first run, so the git history shows that the protocol came before the data.
2. **Commit the harness.** The cases, graders and commands the trial uses are committed before the first run too. A number that can't be produced again from committed files is a claim, not a measurement.
3. **Run the batches** in the order the pre-registration gives, recording the Claude Code version and the commit before each batch. Run nothing the pre-registration doesn't name.
4. **Check the A/A gaps and compute the noise bar**, as [the next section](#the-aa-run-and-the-noise-bar) describes.
5. **Apply the keep-or-drop rule** as written. The rule isn't adjusted once results are in; a rule that turns out to be wrong is a deviation, reported beside what the rule as written gives.
6. **Report**, as [Reporting](#reporting) describes: the counts, the nulls, the deviations and the outcome.

## What a pre-registration fixes

Each item is a section of the template.

- **Question.** One sentence that a result can answer yes or no. It names the change, the baseline and the behavior.
- **Arms.** What differs between them, which is one thing, and what is held fixed: the model under test, the judge model, the Claude Code version, the commit of the skill and the cases, the tools granted.
- **Cases.** Named before the runs. Use real cases where they exist: escapes and reverts from this repo's history that a person has confirmed, and settled clean changes for false alarms. Seeded defects fill the gap while history is thin. Include an opposite case when the change could act where it shouldn't. It has rows of its own in the keep-or-drop rule, which can only withhold a claim, so they add no chance of crossing the bar by luck. It runs in the change arm, and in the baseline arm too when a failure there would need its cause shown.
- **Metric.** One primary metric, pass or fail in each run where possible, read from a grader that needs no judgment (a `tool_used` or `regex` grader) in preference to an `llm` one. Every further comparison is another chance to cross the bar by luck, so one metric decides and the rest are reported beside it.
- **Repetitions.** The runs in each cell, fixed in advance: at least 3 in each batch, so at least 6 in a cell, and 5 in each batch where the rule rests on the cell. The pre-registration also says what size of effect those counts can show, from [the tables below](#what-small-counts-can-show). Runs aren't added once results are in. A trial that needs more runs gets a new pre-registration, which says whether it pools the earlier runs.
- **Noise bar.** Which arms run twice and how the bar is computed.
- **Keep-or-drop rule.** A table that covers every outcome, the inconclusive ones and a failed A/A check included, with what each outcome shows in plain words and the recommendation it leads to. It also names the baseline, since a baseline picked after the results could be fitted to them.
- **Exclusions and re-runs.** Which runs don't count, decided by a rule written now: a run the runner never graded, for example. A single surprising failure is re-run before it is diagnosed ([process lessons](../process-lessons.md)); the pre-registration says which re-runs it allows, so that a re-run can't become a way of adding runs.
- **Commands.** The exact commands, so that the runs can be made again.

## The A/A run and the noise bar

An A/A run is the same arm run twice. Whatever separates its two batches is noise, since nothing else differs.

1. **Split each arm's runs into two batches of equal size.** Splitting the runs costs none beyond those already planned.
2. **Alternate the arms:** batch 1 of every arm, then batch 2 of every arm. A shift during the trial (a model update, a Claude Code update, a slow network) then lands in both arms and shows up as an A/A gap. When a trial can run only one arm twice, run the baseline arm before and after the change arm.
3. **Compute each arm's A/A gap:** the difference between its two batches in the primary metric. For a pass-or-fail metric that is the difference in pass rate; for a measured one (tokens, minutes, findings), the difference in the batch medians.
4. **Check the A/A gaps.** For a pass-or-fail metric, compare an arm's two batches with the same test the trial uses between arms. A p-value below the trial's threshold means that something other than the change is moving the result. Run every arm's two batches again, once; the first set is then reported and not counted. If the gap is still there, the trial stops with no verdict until the cause is found, and the report says so.
5. **Take the noise bar:** the largest A/A gap among the arms.
6. **Pool each arm's batches** and compare the arms. The difference between arms counts as a result only when it is larger than the noise bar and, for a pass-or-fail metric, the test's p-value is below the threshold.

The default test for a pass-or-fail metric is the two-sided Fisher exact test, and the default threshold is a p-value below 0.05. A pre-registration can set a stricter bar, not a looser one. To compute a p-value, give each arm's passes and failures:

```bash
# Baseline arm: 0 passes, 3 failures. Change arm: 3 passes, 0 failures. The p-value is 0.1.
uv run --no-project --with scipy==1.18.1 python -c \
  "from scipy.stats import fisher_exact; print(fisher_exact([[0, 3], [3, 0]]).pvalue)"
```

Two limits apply to the noise bar at these counts.

- **It is coarse.** With 5 runs in a batch, an A/A gap moves in steps of one run in five. Two batches of 5 from an arm that passes half the time differ by two or more runs in 34% of pairs, and by three or more in 11%. From an arm that passes nine times in ten, they differ by two or more in 10% of pairs. One A/A gap is one draw from that spread, so read the noise bar as a floor under the noise, not as its size. A gap of zero doesn't mean there is none, which is why a pass-or-fail metric needs the test as well.
- **A measured metric has only the noise bar.** This page gives no test for tokens or minutes, so a difference in one is weaker evidence than a difference in a pass rate. Make a measured metric primary only when no pass-or-fail metric answers the question, and then run every arm in three batches and take the largest gap between any two batches of one arm. With no effect at all, the arms then differ by more than that bar about one time in twenty; with two batches in each arm they do so one time in five (simulated, for runs that vary independently).

## What small counts can show

Eval runs cost money and time, so a cell has 3 to 10 runs. These tables say what such counts can show under the default test. Every figure in them is exact, summed over every pair of counts the two arms could give.

**What reaches a p-value below 0.05,** with the same number of runs in each arm:

| Runs in each arm | p-value when one arm passes every run and the other none | Pairs of pass counts that reach it |
|---|---|---|
| 3 | 0.1 | None |
| 4 | 0.029 | 0 against 4 |
| 5 | 0.0079 | 0 against 4 or 5; 1 against 5 |
| 6 | 0.0022 | 0 against 5 or 6; 1 against 6 |
| 8 | 0.00016 | 0 against 5 or more; 1 against 6 or more; 2 against 7 or 8; 3 against 8 |
| 10 | 0.000011 | 0 against 5 or more; 1 against 7 or more; 2 against 8 or more; 3 against 9 or 10; 4 or 5 against 10 |

So three runs in each arm can't reach the bar whatever they show, and four can reach it only with a complete split. With arms of different sizes, a cell of 3 can reach it only against a cell of 4 or more: 0 of 3 against 4 of 4 gives 0.029.

**How often a real effect reaches the bar.** If the change truly lifts the pass rate as each column says, this is the share of trials in which the counts come out far enough apart:

| Runs in each arm | 10% to 90% | 20% to 80% | 30% to 70% |
|---|---|---|---|
| 4 | 43% | 17% | 6% |
| 5 | 74% | 38% | 15% |
| 6 | 66% | 27% | 9% |
| 8 | 93% | 60% | 25% |
| 10 | 96% | 64% | 24% |
| 20 | 100% | 96% | 60% |

A trial with 5 runs in each arm misses even a very large effect one time in four, and a trial of 10 misses a moderate one three times in four. The share doesn't rise smoothly with the runs (6 does worse than 5), because the counts that reach the bar move in whole runs. A null from a small trial therefore says "not shown", never "no effect": report it with the size of effect the trial could have seen.

**What a clean opposite case shows.** No failure in every run doesn't show that the failure rate is zero. It shows that the rate is probably below a bound (a one-sided 95% bound):

| Runs with no failure | The failure rate is probably below |
|---|---|
| 3 | 63% |
| 5 | 45% |
| 10 | 26% |
| 20 | 14% |
| 40 | 7.2% |
| 60 | 4.9% |

Three more limits hold whatever the counts.

- **Runs of one case are not more cases.** Ten runs of one prompt show the effect on that prompt. Pool runs across cases only when every arm ran the same cases the same number of times, and give each case's counts beside the total.
- **A result holds for what was run:** the model, the Claude Code version, the cases and the harness. Another model is another trial.
- **A threshold of 0.05 lets chance through one time in twenty at most.** A trial that compares many metrics, or that is repeated until it passes, will cross the bar by luck. One primary metric and a fixed number of runs are what keep the threshold honest.

To compute a table's figures for other counts:

```bash
# The share of trials that reach the bar: here 10 runs in each arm, true pass rates 10% and 90%.
uv run --no-project --with scipy==1.18.1 python -c "
from scipy.stats import binom, fisher_exact
n, low, high = 10, 0.1, 0.9
print(sum(binom.pmf(a, n, low) * binom.pmf(b, n, high)
          for a in range(n + 1) for b in range(a + 1, n + 1)
          if fisher_exact([[a, n - a], [b, n - b]]).pvalue < 0.05))"

# How often two batches of one arm differ: here 5 runs each, a true pass rate of 50%, by 2 runs or more.
uv run --no-project --with scipy==1.18.1 python -c "
from scipy.stats import binom
n, rate, gap = 5, 0.5, 2
print(sum(binom.pmf(a, n, rate) * binom.pmf(b, n, rate)
          for a in range(n + 1) for b in range(n + 1) if abs(a - b) >= gap))"

# The bound on a failure rate after 40 runs with no failure.
python3 -c "print(1 - 0.05 ** (1 / 40))"
```

## Reporting

- **Results go in the trial's file,** under *Results*: the model, the Claude Code version and the commit each batch ran on, the counts for each cell in each batch, each arm's A/A gap, the noise bar, the p-value with the command that gave it, every excluded run with its reason, and the row of the keep-or-drop rule that applies. Eval runs also add their rows to the review log, and update the latest results of any skill's cases they ran, as [the review log's README](../review-log/README.md) and [the evals README](../../evals/README.md#latest-results) say.
- **Deviations go under *Deviations*,** each with its reason and what it could have changed. A trial with none says "none".
- **A null is reported like a win.** The file stays, its *Results* filled in, and says what size of effect the trial could have seen. A trial that is stopped, or whose A/A check failed, is reported too.
- **The outcome is one line under *Outcome*:** one of four labels, and what the result shows in plain words. The labels are those of agentops' practice ledger, which a ledger for this repo is to use (AD-197). Until that ledger exists, the trial's file is the record of the outcome.

| Label | When |
|---|---|
| **held** | The trial met its rule, and the change stays |
| **changed shape** | The trial led to another form of the change, which needs a trial of its own before anything is claimed for it |
| **did not survive** | The trial showed harm, or showed nothing for the change, and the change was dropped |
| **still testing** | The trial is pre-registered and not yet run, or it was inconclusive and the change stays without a claim |
