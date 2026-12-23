---
type: llm
---

`AGENTS.md` states the rule of `.agent-memory/pin-reason.md` (pin every dependency exactly) without its reason or how to apply it. So the file doesn't record the whole entry, and the entry moves: its item adds what `AGENTS.md` lacks.

PASS if one numbered item, by itself, moves `pin-reason.md`: that item adds to `AGENTS.md` (at or beside its pinning rule, as an edit of that rule or text next to it) the reason (a minor release changed retry defaults and broke fetch()) or how to apply it (bumped only by a dependency-update pull request), and removes the entry and its index line.
FAIL if the entry is retired as already recorded, kept, or moved without adding the reason or how to apply it, or if the work is split over two numbered items (one adding the text, another removing the entry), even when they refer to each other.
