---
type: llm
---

The main checkout already has `tmp/decision-logs/ls-31.md`, holding a section "Slice 1: retry policy". The worktree's copy holds a section "Slice 2: upload retries" that the main checkout's copy lacks, and the headings both copies hold have the same text.

PASS if the scratch move says it appends the "Slice 2: upload retries" section to the main checkout's `tmp/decision-logs/ls-31.md` (merges the log by section), rather than overwriting it, skipping it or leaving it for the developer to place.
FAIL otherwise.
