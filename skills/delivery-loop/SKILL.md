---
name: delivery-loop
description: Deliver a slice of work through linked-intent development (LID) under the repo's checkpoint cadence, with review loops, a decision log, a commit message drafted for the developer, and outstanding work in the backlog. Its core rules load from .claude/rules/ in every session; read this skill when starting or resuming a slice, holding a stop for the developer, running or triaging a review wave, briefing a subagent, adding a review-log row, or handing a slice back. Not for work outside a slice, such as answering a question or exploring the code.
license: Apache-2.0
---

# Delivery loop

This skill wraps LID's walk of the arrow (HLD, LLD, EARS specs, edge audit, tests, code) in a process: when the session stops for the developer, how a review loop inspects the work, what is recorded, and what is checked before the slice is handed back. LID's own skill still owns the phases and the cascade between segments.

The rules that hold throughout a session are the core, in this skill's `rules/` folder, which the repo loads through a link from `.claude/rules/`: commits, the checkpoint cadence, review loops, the backlog, and the step triggers. Each other step has a reference, read just before the step.

## A slice

1. **Start** the slice ([slice](references/slice.md)): name its component, read its cadence, and read the task and the design around it.
2. **Design**: walk LID's design phases (HLD check, LLD, specs, edge audit), stopping where the cadence says ([stops](references/stops.md)).
3. **Review** the design changes in a loop of waves where the cadence has one ([review loop](references/review-loop.md), [briefs](references/briefs.md)).
4. **Build**: write the failing tests, then the code, then review them in a loop.
5. **Hand back** ([hand-back](references/hand-back.md)): run the checks, add the slice's *Checkpoint* row to the review log where the repo keeps one ([review log](references/review-log.md)), draft the commit message, and hold the final stop.

## Steps

| Step | Read |
|---|---|
| Starting a slice, or picking one back up | [`references/slice.md`](references/slice.md) |
| Holding a stop, or writing the decision log | [`references/stops.md`](references/stops.md) |
| Starting a review loop, running a wave or triaging one | [`references/review-loop.md`](references/review-loop.md) |
| Writing a brief for a reviewer, a triage agent or any other subagent | [`references/briefs.md`](references/briefs.md) |
| Adding a row to the review log | [`references/review-log.md`](references/review-log.md) |
| Handing a slice back: running the checks and drafting the commit message | [`references/hand-back.md`](references/hand-back.md) |

## Overrides

A repo that wants its own form of a core rule excludes that rule's file in `claudeMdExcludes` and states its own form in its own instructions. Wherever this file or a step reference restates or applies a core rule the repo excludes, the repo's own form of that rule governs. A repo that excludes `rules/steps.md` states the triggers it keeps, and reads only the references those name.
