---
id: AD-80
title: Run the prior-art access-settings eval cases
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-23T07:03:47Z'
labels:
  - spec
  - partly-done
milestone: m-3
dependencies: []
references:
  - docs/intent/prior-art-search/prior-art-search-specs.md:64
  - docs/intent/prior-art-search/prior-art-search-specs.md:66
  - docs/intent/prior-art-search/prior-art-search-specs.md:111-125
  - docs/intent/prior-art-search/prior-art-search-specs.md:260
  - docs/intent/prior-art-search/prior-art-search-specs.md:269
  - PRIOR-ACC-001
  - PRIOR-ACC-015
  - PRIOR-SRCH-014
  - PRIOR-SRC-010
priority: medium
type: eval
performer: human
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Run with `mise run eval` the cases settings-canary (last run once on 2026-11-09, before later spec changes), settings-not-ignored and settings-required-missing (never run). They cover the open eval-only specs PRIOR-ACC-001 to PRIOR-ACC-009, PRIOR-ACC-012, PRIOR-ACC-013, PRIOR-ACC-015, PRIOR-SRCH-014, PRIOR-SRCH-016, PRIOR-SRC-007 and PRIOR-SRC-010. Paste the output for triage.

**Why it matters:** Verifies that API keys never leak into notes, prompts or commands.

**Why the developer:** the developer runs paid evals and holds the keys

**Status when filed (partly-done):** settings-canary passed 1 run on 2026-11-09; the other two never run; specs still `[ ]`
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-21 (from AD-99): AD-99 added graders to these cases for its new specs, and left their runs here. settings-canary: state-command.md is now a `tool_used` check of the settings-state command (PRIOR-ACC-024; the command now prints only named keys). settings-not-ignored: file-not-read-reported.md (PRIOR-ACC-018, PRIOR-ACC-020's "file wasn't read" clause). settings-required-missing: undecided-settings.md (PRIOR-ACC-018, PRIOR-ACC-020) and the case also cites PRIOR-SRCH-027; it was run once on 2026-12-21 (docs/review-log/2026-12-21-prior-art-search.md, Evals row 17) and failed only undecided-settings, with the details in a list above the ledger table rather than in its Setup column. Run settings-canary and settings-not-ignored, and settings-required-missing again, when this task is picked up.

2026-12-23: settings-not-ignored run (review log 2026-12-23-prior-art-search.md, Evals 20-24): 0/3. settings-canary not re-run.
<!-- SECTION:NOTES:END -->
