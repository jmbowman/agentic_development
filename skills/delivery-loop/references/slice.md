# Starting a slice

## The component

Name the slice's component at intake: the design segment it mainly changes. The slice keeps its scratch files under `tmp/review-waves/<component>/`: the decision log (`decisions.md`) and one folder per review wave. Wave folder numbers run on across the component's slices, so a new slice's waves continue the numbering and nothing is moved. Two slices of one component at once run in separate worktrees.

## The cadence

Read the cadence as the core's `rules/cadence.md` says, and write it under the slice's heading in the decision log ([stops](stops.md)). Where the repo excludes `rules/cadence.md` and states no cadence of its own, every-phase applies, as that file in this skill describes it.

## Before drafting

Read the task and the design around it. When the design draws on decisions, check that they agree on every case the design covers, and raise a disagreement before drafting, as your cadence has you handle a question (at intake under three checkpoints): left to the review loop, it returns as a fork in wave after wave.

## Picking a slice back up

Read the decision log: its heading's cadence, any cadence asked for since, the rows, and the lines under the table, which say which checkpoints were held and what the developer ruled. Then, if the slice has run a wave, read its latest wave folder's `triage.md` and its note of what the fixes changed, so the next wave's brief is built from them and not from memory.

## Which segment owns a file

To find the design behind a file, look in this order:
1. its `@spec` lines (`git grep -n "@spec" -- <file>`), then the folder of the specs file that defines the ID;
2. for a file with no `@spec` line, the "Lives in" column of the HLD's components table (`@spec` sits only at a behavior's entry point, so skill text, workflows and helpers often have none);
3. a search of the design docs for the file's path.

Then read that segment's LLD. A file none of these finds, such as a test suite's shared fixtures, is shared infrastructure: say so rather than guess an owner.
