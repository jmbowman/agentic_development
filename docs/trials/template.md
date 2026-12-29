# Trial: <the change, in a few words>

Copy this file to `docs/trials/<date>-<slug>.md`, replace each line in italics, and delete this paragraph. [Pre-registered trials](../wiki/pre-registered-trials.md) says what each section fixes and how to run the trial. Everything down to *Commands* is written and committed before the first run. The last three sections are filled in after the runs, in a later commit.

- **Pre-registered:** *the date this file was written, before any run*
- **Kind:** *a controlled comparison: on eval cases, or on real slices that every arm carries out*
- **Task:** *the backlog task that runs the trial*

## Question

*One sentence that a result can answer yes or no, naming the change, the baseline and the behavior. Then what is already known, and why those earlier runs don't settle it.*

## Arms

*The baseline arm and the change arm, and the one thing that differs between them.*

*What is held fixed: the model under test, the judge model, the Claude Code version, the commit of the skill and the cases, the tools granted.*

## Cases

*Each case by name, with the arms it runs in. Say which cases test the effect and which are the opposite case, where the change must not act.*

## Metric

*The primary metric: what is counted in each run, and which grader or record it is read from, for the effect and for any opposite case. Then any secondary metrics, which are reported and not ruled on.*

## Repetitions

*The runs in each cell and in each batch, the total, and the order of the batches. Then the size of effect those counts can show, from the guide's tables. Runs aren't added once results are in.*

## Noise bar

*Which arms run in two batches, how each A/A gap is computed, and what the A/A check is.*

## Keep-or-drop rule

*The test and its threshold. Then a table that covers every outcome, inconclusive ones and a failed A/A check included:*

| Outcome | What it shows | Recommendation |
|---|---|---|
| *the condition, in counts* | *in plain words* | *keep, change, drop, or no ruling* |

*The developer rules keep, change or drop.*

## Exclusions and re-runs

*Which runs don't count, and which re-runs are allowed, decided now.*

## Commands

*What must exist before the runs, then the exact commands in order.*

## Deviations

*After the runs: each departure from the sections above, with its reason and what it could have changed. "None" when there is none.*

## Results

*After the runs: the model, the Claude Code version and the commit each batch ran on, the counts for each cell in each batch, each arm's A/A gap, the noise bar, the p-value with the command that gave it, every excluded run with its reason, the review-log rows that report the runs, and the row of the keep-or-drop rule that applies. A null is reported here like any other result, with the size of effect the trial could have seen.*

Not run yet.

## Outcome

*After the developer's ruling: one of **held**, **changed shape**, **did not survive** or **still testing**, with what the result shows in plain words. A practice ledger collects this line.*

Still testing: pre-registered, not yet run.
