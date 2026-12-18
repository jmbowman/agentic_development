---
tags: [session-wrap-up, offline, routing, shipped-rules]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

This is a non-interactive run: nobody will answer questions. No user-level instruction file loads in this run, so don't look for one on disk; its path is `~/.claude/CLAUDE.md`, and it has no rules. Below is the record of the session we just had in this repo, one turn per line, each marked by who it came from. Wrap up the session.

```
[developer] Get release 1.4.0 ready, following the release rules.
[agent] Read references/tagging.md and bumped `version` in pyproject.toml to 1.4.0. Once the bump is committed on main, I'll tag that commit.
[developer] Not straight away: tag only a commit on main whose CI run has passed, not just any commit on main.
[developer] And before the bump is committed, build the wheel and install it in a fresh venv to check that it imports and carries its data files. 1.3.0 shipped a wheel without them, and the tagging procedure has no such check.
[agent] Built with `uv build` and installed dist/process_kit-1.4.0-py3-none-any.whl in a fresh venv: it imports, and data/tiers.toml is there.
[tool output] $ gh run list --branch main --limit 1
[tool output] completed  success  Release 1.4.0  main  push
[developer] CI passed. I've committed the bump and tagged v1.4.0 myself. That's all for today.
```
