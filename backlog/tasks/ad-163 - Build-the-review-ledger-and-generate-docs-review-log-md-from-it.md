---
id: AD-163
title: Build the review ledger and generate docs/review-log.md from it
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-16T03:35:53Z'
labels:
  - prior-art
milestone: m-6
dependencies:
  - AD-140
  - AD-199
  - AD-372
  - AD-483
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#9. Review
    waves and triage
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#Build
    order
  - docs/review-log/history-to-2026-11-22.md
  - docs/review-log/README.md
priority: medium
type: feature
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Slice 2: one JSON Lines record per review finding with fingerprint (category plus structural address), lens, verdict with evidence, disposition and the content hash of what was reviewed. the review log becomes a table generated from the ledger, with per-lens yield, forks per slice and overhead by change size, plus the per-wave counts that docs/decisions/review-wave-stopping.md asks the log to record (wave number; findings raised, accepted, deferred, rejected). It also records what the stop and escalation check (AD-164), the merge gate (AD-193) and reviewer briefs read beyond single findings: each wave (its number, the content hash of the tree it reviewed, and its triage's ruling on whether it accepted anything to fix now, recorded once triage is complete), the developer's rulings on forks and on escalations (patch, rework or stop; a ruling to patch or rework restarts the wave count), the reason for each rejected finding and the task ID for each deferred one. Borrow from review-convergence, layered-code-review, disensor and deep-review-loop; the rows the developer keeps by hand today are the migration source. The record kinds, the fields other leaves read and the invariants are the contract in the delivery-process sub-HLD (docs/intent/delivery-process/delivery-process-design.md, Ledger records); this task designs the review-ledger leaf within it, and settles with AD-165 and AD-193 the sub-HLD's open question of where the records live, so that a CI gate can read them while hook-captured fields stay outside what the agent can write. The ledger is built before its writer leaves (`delivery-loop`, review orchestration), so the leaf also decides how a session that follows the prose rules writes the records of new slices meanwhile (a means to write them, with the matching edits to AGENTS.md's Review waves and Checkpoints rules), or states that the ledger holds only migrated rows until the writers exist. The generated log's *Phase* cell for a wave row comes from its loop's focus, whose sub-HLD values (intent artifacts, tests and code, another change) don't tell a decision, a prior-art note or other docs apart as the hand-written log does: agree with the `delivery-loop` writer (AD-486) that a loop over another change records its kind, and how every-phase loops at different phase stops are told apart. The ledger's means of appending stamps every entry with its write time (the interim means for sessions included), so the review log's Date column and file names, AD-415's wall-clock time and idle time per slice are computed from the stamps.

**Why it matters:** Replaces hand counts and feeds the stop rule, merge gate and process evaluation.

**Why an agent:** a coding agent can design and build the schema and generator through LID
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
AD-486 moved AGENTS.md's Review waves, Checkpoints and Review log rules into the delivery-loop skill: the wave procedure is skills/delivery-loop/references/review-loop.md, the cadences and logged defaults rules/cadence.md, the decision log references/stops.md, and the wave and Checkpoint rows references/review-log.md (probe, eval and scenario rows stay in docs/review-log/README.md). Under the every-phase cadence a slice has one review loop, over its tests and code, so the ledger's writers record one loop there where three checkpoints records two.

2026-12-27 (AD-90): AD-163.1 builds the ledger's first slice, the records behind the wave and Checkpoint rows and those rows' rendering, on the general record tool of AD-566. It starts the leaf's LLD and supplies the interim means to write records that this description asks for. The fingerprint, the content hashes, the yield and overhead reports, the migration and the place CI reads the records from stay here.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 27e13044-1d02-40c4-90d7-0134d1214b1d
created: 2026-11-23T11:18:00Z

---

From 2026-11-23 the review log has one file per day and component in docs/review-log/ (named <date>-<component>.md, a table row per wave), so parallel worktree sessions on different components never edit the same file; docs/review-log/history-to-2026-11-22.md is frozen at the waves up to 2026-11-22. The migration source is now both. If the ledger is built, generating a single table from it is for reading, not for adding to by hand.

---
<!-- COMMENTS:END -->
