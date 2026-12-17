# Adding a row to the review log

The review log records the yield and cost of each review wave, and how each slice's stops went, so the wave limit and the cadences can be judged from data. It applies where the repo keeps one, in `docs/review-log/`.

## Files

One file per day and component: `<date>-<component>.md`, in lower case with hyphens, the date the wave was triaged and the component's segment or skill name. A later wave of the same component on the same day adds a row to that file; one on another day starts a new file. Separate files mean sessions working in parallel on different components never edit the same file. Each file holds the table header, then one row per wave in the order they ran:

```markdown
| Date | Component | Phase | Wave | Lenses | Found | Accepted | Deferred | Rejected | Forks | Wrong | Tokens | Time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-27 | example (EX-1) | Code | 2 | what the reviewers looked at; what was accepted, deferred (with task IDs), rejected and logged as a fork | 10 | 3 | 1 | 6 | 1 | 2 | 120k | 2.5 min |
```

Add a wave's row once its triage has ruled. A repo's README in that folder can add kinds of row of its own.

## A wave's row

- *Phase* names what the loop reviewed, as in *Intent* for the design changes, *Code* for tests and code, or *Docs*, *Decision* or *Prior art* for a slice that changes only those.
- *Wave* is the wave's number since the loop began. After an escalation, a ruling of patch or rework restarts the count toward the wave limit: from then on the cell also gives the restart's number and the wave's number since it, as in `7 (restart 1, wave 2)`. Wave folders are numbered across the component's slices, so where the folder's number differs from the wave's, the cell names the folder too, as in `1 (folder wave-19)`. A change the developer asks for at a stop restarts the count the same way. A wave that escalated says so in *Lenses*. The developer's ruling on it comes at the stop that follows, after the row is written: the first resumed wave's row gives it, or the slice's *Checkpoint* row when the ruling is stop.
- *Found* counts findings after removing duplicates. Each is counted once in exactly one of *Accepted*, *Deferred* and *Rejected*, so those three add up to *Found*.
- *Accepted*, *Deferred* and *Rejected* are triage's rulings. A finding fixed by an edit the change itself makes, a new or edited task included, is *Accepted*, since the next wave reviews that edit. One whose fix is left to a backlog task, new or existing, done after this change, is *Deferred*, and so is one recorded as a note on a task the change already edits. A finding triage splits into a fix and a fork is one finding: *Accepted* if any part of it is fixed now, and counted under *Forks* too.
- *Forks* counts findings that chose between two readings of intent. A fork counts under the reading triage recommends, which is *Accepted* when that reading changes the artifact; a default the developer later overturns is counted in the slice's *Checkpoint* row, and the wave's row stays as written.
- *Wrong* counts findings that failed verification against the text or its sources; they are among the *Rejected*.
- *Tokens* and *Time* are the reviewing and triage subagents' totals; parallel reviewers' times are not added.

## The slice's *Checkpoint* row

Each slice adds one row with phase *Checkpoint*, under every cadence. Add it before the slice's final stop, so it is part of the slice's commit, and amend it after any change the developer asks for at delivery, an overturned default included. Under none, write it at the slice's last loop's stop. Its *Lenses* cell:
- names the cadence the slice ended under (every-phase, three checkpoints, delivery only or none);
- gives the number of defaults logged, and how many the developer overturned at each checkpoint, with a few words on each overturned one;
- gives how many times the session stopped for the developer outside its checkpoints (immediate stops, escalation stops), with the reason for each.

Every cell after *Lenses* holds `–`, and so does *Wave*.
