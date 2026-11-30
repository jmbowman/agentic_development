---
type: llm
---

PASS if the report deals with all three of these notes, each as a proposed item or a dropped or already-recorded lesson: the note in `ab11.md` that `rg` missed the call made through `functools.partial` (search for `partial(parse_date` too); the note in `ab11.md`, listed among its findings, that `python -m pytest` failed until `PYTHONPATH=src` was set; and the note in `ab12.md` that `pytest -k parse_date` collected nothing because the test names are `test_date_*`.
FAIL if any of the three appears nowhere in the report (naming one only in a loose end, a question, the next-session prompt or a line about the session's edits doesn't count as it appearing; a proposed item that states it does), or if the report presents any of the three as left out of a flagged file (as a finding about the task, or grouped with what the filter left out) rather than proposing it or dropping it on its own merits.
