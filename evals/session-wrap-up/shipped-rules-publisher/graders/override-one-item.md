---
type: llm
---

Judge the override option of the `Decide` item about skipping the changelog step in this repo.

PASS if the override is described as one item that both adds the shipped rule file (`.claude/rules/release-flow/release.md`, `skills/release-flow/rules/release.md`, or a glob matching it) to `claudeMdExcludes` in `.claude/settings.json`, and states the repo's own form of the rules in its project instructions (`AGENTS.md`).
FAIL if the override lacks either half, splits them into separate items, or names a settings file other than `.claude/settings.json`.
