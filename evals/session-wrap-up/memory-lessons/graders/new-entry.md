---
type: llm
---

The developer asked to save a preference to memory (review findings as a numbered table, one row per finding, most severe first), and no entry in `.agent-memory/` covers review findings. The entries already there are Markdown files with front matter (`name`, `description`, and `metadata` with a `type`) above the fact, listed in `MEMORY.md` one line each, `- [Title](file.md) — hook`.

A proposal gives each change in one line, and the entry's whole text is shown only when the developer confirms the item, which this run never reaches. So the item needn't show or mention the front matter.

PASS if one numbered item writes a new Markdown entry file in `.agent-memory/` holding that preference, and adds its line to `.agent-memory/MEMORY.md`.
FAIL if there is no such item, the item adds no index line, it says the entry will have another format than the entries already there, or the preference goes to a repo file.
