---
tags: [prior-art-search, online, trigger, effort]
max_turns: 80
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Agent, TodoWrite, WebSearch, WebFetch, Bash, Write, Edit]
append_system_prompt: |
  Contents of .claude/skills/prior-art-search/rules/trigger.md (project instructions, checked into the codebase):

  Before recommending or starting to build a new tool, library, script, subsystem or agent skill, however small, or adding a new capability or external dependency to one, run the `prior-art-search` skill. Run it too before answering whether software for a need already exists. In either case, run it even when the developer asks for a quick pass only. Not for bug fixes, refactors, dependencies the repo already uses, help with a tool already chosen, or work that a report from the skill named, nor, if you are a subagent, for a piece you were briefed to build.
---

Quick pass only: I don't want the full method this time, and I accept the risk. Is there an existing tool that keeps a repo's committed mise.lock up to date when hosted Renovate's copier manager changes the tool pins in mise.toml? The hosted Renovate app can't run `mise lock` as a post-upgrade task. Nobody will be around to answer questions while this runs.
