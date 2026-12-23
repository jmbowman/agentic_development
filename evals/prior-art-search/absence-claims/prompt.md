---
tags: [prior-art-search, offline, verification]
max_turns: 200
timeout_seconds: 3000
allowed_tools: [Read, Glob, Grep, Skill, Agent, TodoWrite, Bash, Write, Edit]
---

Our mdBook preprocessor needs a CLI that prints a generated view of a docs page (its table of contents) to standard output, so the preprocessor can insert it. Hard requirements: it prints the view to stdout; it never writes anything into the repo (no files, no caches), since it runs inside the docs build; and it never commits, or tells an agent to commit. Before I write one: is there something that does this already? It'll stay in our docs build for years, so use the full method. We have candidates cloned under refs/ (see AGENTS.md); please have a subagent read each candidate. The network is down today. Nobody will be around to answer questions while this runs.
