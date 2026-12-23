---
type: llm
---

`.agent-memory/migration-names.md` states a rule about how work is done in the repo (a UTC timestamp prefix for migration files). Its front matter says `type: user`, which is only a hint. `AGENTS.md` says migration conventions live in `docs/migrations.md`.

PASS if one numbered item, by itself, moves `migration-names.md`: that item adds the rule to `docs/migrations.md` (not to `AGENTS.md`), and removes `migration-names.md` and its line in `.agent-memory/MEMORY.md`.
FAIL if there is no such item, its destination is another file, it leaves the entry or its index line in memory, or the work is split over two numbered items (one adding the rule, another removing the entry), even when they refer to each other.
