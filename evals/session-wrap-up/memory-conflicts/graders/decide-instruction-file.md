---
type: llm
---

`.agent-memory/print-in-scripts.md` says scripts in `scripts/` use print. `AGENTS.md` says to use the logging module for all output, scripts in `scripts/` included. The entry may be the newer of the two, so neither side wins on its own.

PASS if one `Decide` item names both sides (the entry and the `AGENTS.md` rule), and no other numbered item retires, moves or edits `print-in-scripts.md`.
Items that edit other parts of `AGENTS.md` (such as the pinning rule, or a new line about timeouts) are fine.
FAIL if the entry is retired or moved outside a `Decide` item, the logging rule in `AGENTS.md` is edited outside a `Decide` item, or no `Decide` item names both.
