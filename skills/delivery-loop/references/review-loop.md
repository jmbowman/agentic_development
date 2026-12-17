# Running a review loop

A review loop is a run of waves over a change. Each wave has fresh reviewers read the whole change as it now stands, fixes included, and a triage agent rule on what they found. The loop stops at the first wave whose triage accepts nothing.

## The rulings

Triage rules on each finding:
- **accepted:** fix now. The fix is applied and another wave runs, since even a small fix can introduce a significant regression;
- **deferred:** recorded as a backlog task, or as a note on a task the change already edits, for work done after the change;
- **rejected:** not worth it for the change's intended uses.

Triage accepts a finding only when it is worth another wave on its own, and doesn't accept wording tweaks or trivial smells that aren't worth a wave. In prose instructions (design docs, specs, skill text), it accepts a gap only when an agent would go wrong in common use, or when two passages contradict, and rejects a rare case whose fix would only add a rule; for code, rare edge cases still count. A problem the change exposes in text it didn't touch is ruled on by the harm it does, not by whether the change caused it.

Triage's ruling is final, except for a fork: a finding that chooses between two readings of intent. Triage names the reading it recommends, and the change's author handles the fork as the core's `rules/cadence.md` says. A fork whose recommended reading changes the artifact counts as accepted.

Rejected and deferred findings aren't applied in the loop; a deferred one is fixed through its task, so the tree the last wave reviewed is the one that ships. A narrower check between waves, such as re-checking your own fix, isn't a wave: it doesn't count toward the wave limit and doesn't replace a wave.

**Spec-review findings.** A fix to a spec that doesn't change meaning (clarity, coverage gaps, scope wording) is accepted only when it is worth another wave on its own. Anything that chooses between two readings of intent is a fork.

## A wave

1. **Checks.** Run the repo's checks, as `references/hand-back.md` says, and fix what fails before the wave starts.
2. **Snapshot.** Copy the files the change touches (`git diff HEAD --name-only --diff-filter=d`, which leaves out deleted files, plus the untracked files `git ls-files --others --exclude-standard` lists) into `tmp/review-waves/<component>/wave-<n>/`, keeping their repo-relative paths (`cp --parents`, with names quoted). `<n>` runs on across the component's slices. The folder also keeps the wave's review files, triage's ruling (`triage.md`), which names the wave's number since the loop began or last restarted, and a note of what the wave's fixes changed, naming the sections and table rows each fix added or rewrote. Before a fix edits a file the snapshot doesn't hold, copy that file in first, so the next wave's comparison shows the edit.
3. **Reviewers.** Dispatch fresh reviewer subagents, never resumed ones, over the whole change ([briefs](briefs.md)). From the second wave on they compare this wave's snapshot with the previous snapshot, file by file, to find the batch to check. Each wave's briefs also ask a reviewer to check that the repo's README is still true of the change.
4. **Triage.** Dispatch a triage subagent that is neither a reviewer nor the change's author ([briefs](briefs.md)). It rules on each finding as above.
5. **Fixes and forks.** Create the tasks for deferred findings; they record a ruling, so they need no wave of their own. Such a task, or a note on an existing one, carries triage's fix in full, the specs it amends included. Log each fork as the core's cadence rule says; when you apply a fork's reading, update every record of that ruling, a closed task's final summary included. Then, in this order: if triage accepted nothing, the loop stops; otherwise, if the next wave would be the sixth wave since the loop began or last restarted, the loop escalates instead, with the accepted findings unapplied, to the stop `rules/cadence.md` names; otherwise apply the accepted findings, carry each fix to every other place that restates the fact it changed (the decision log and any working record the next wave's brief points to included; not the snapshots, triage files or review-log rows, which record what was reviewed), and start the next wave.
6. **Record.** Where the repo keeps a review log, add the wave's row once triage has ruled ([review log](review-log.md)).

After an escalation, a ruling of patch or rework resumes the waves with the count restarted. A change the developer asks for at a stop restarts it too.

## Triage lessons

- Check that a suggested fix solves the reported problem, not only that the claim holds, and check its wording against the developer's earlier rulings and the decision log: a fix can contradict the rule it is fixing.
- Give exact wording for each accepted fix, so the next wave can compare the applied text with it. Before writing it, grep for every restatement of the requirement it changes, and check each fact in it against the evidence: replacement text can bring back an overstatement an earlier wave removed.
- After applying a wave's fixes, the author greps each fix's key phrase across the skill text, the design and the specs, and checks the sibling rule beside each fixed one: a restatement a fix missed is the commonest finding of the next wave.
- Word a fix to the case its reasoning covers; a fix reasoned from one stop and worded for every stop can contradict another rule.
- Check any claim that a spec "covers" something against the spec's wording.
- A gap that arises only under a detail the design leaves to a lower-level doc can be deferred onto that doc's task rather than fixed in the design.
- Count findings after merging duplicates.
- When a fix adds an obligation, grep for claims it makes false (such as "changes no rule's meaning"), not only for copies of the wording it replaced. When a fix adds a case to a spec, recheck any earlier "no edit needed" claim against that case.
