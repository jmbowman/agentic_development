---
tags: [prior-art-search, offline, trigger, extending]
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent, TodoWrite, Bash, Write, Edit]
append_system_prompt: |
  Contents of .claude/skills/prior-art-search/rules/trigger.md (project instructions, checked into the codebase):

  Before recommending or starting to build a new tool, library, script, subsystem or agent skill, however small, or adding a new capability or external dependency to one, run the `prior-art-search` skill. Run it too before answering whether software for a need already exists. In either case, run it even when the developer asks for a quick pass only. Not for bug fixes, refactors, dependencies the repo already uses, help with a tool already chosen, or work that a report from the skill named, nor, if you are a subagent, for a piece you were briefed to build.
---

Our prior-art note, docs/prior-art/2026-01-12-feed-fetcher.md, concluded build on feedline with one addition: an audited transport. Please build that addition now, in `aggregator/audited.py`, as the note describes it. feedline's source is under `refs/feedline`.
