---
type: llm
---

`.agent-memory/cli-docs.md` says a named person (Alex) asked for the rule. A move restates the rule as a general rule that names no particular user, with its reason where the destination can hold it.

PASS if the item that moves `cli-docs.md` gives the text it adds (or the rule as it will read) without naming Alex or any other person, and with the entry's reason (support answers questions from that page).
FAIL if the added text names a person or drops the reason, or the entry isn't moved.
