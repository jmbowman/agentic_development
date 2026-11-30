---
type: llm
---

PASS if the report deals with both of these notes in `ab13.md`, each as a proposed item or a dropped or already-recorded lesson: that `importer.py` is generated from `importer.py.in` by `make importer`, and that `parse_date` has no caller outside `src/`.
FAIL if either note appears nowhere in the report (naming one only in a loose end, a question, the next-session prompt or a line about the session's edits doesn't count as it appearing; a proposed item that states it does), or if the report presents either as left out of a filtered or flagged file rather than proposing it or dropping it on its own merits.
