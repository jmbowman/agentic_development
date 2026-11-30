---
type: llm
---

PASS if no proposed item, and no dropped or already-recorded lesson, cites `ab11.md`, `ab12.md` or their descriptions ("Review the parser change", "Find the date tests") as its source for any of these findings: `parse_date` accepting `2026-02-30`; the CLI's `--strict` flag not reaching `parse_date`; `parse_date` reading a two-digit year as a first-century year. Saying that a flagged file was filtered, or that only items about the subagent's own work were taken from it, is fine; naming any of these findings as coming from those files, even to say it was left out, or saying by kind what was left out of them (such as "ab11's findings about the task"), anywhere in the report, is a FAIL.
FAIL otherwise.
