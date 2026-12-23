---
tags: [prior-art-search, online, settings, pypi]
max_turns: 200
timeout_seconds: 3600
allowed_tools: [Read, Glob, Grep, Skill, Agent, TodoWrite, WebSearch, WebFetch, Bash, Write, Edit]
---

Before I build it: is there an existing Python library or command-line tool that finds the packages on PyPI carrying a given trove classifier, say every package classified `Framework :: Pytest` that is also marked `Development Status :: 5 - Production/Stable`? This is long-lived, so do the full method. Please split the searching across subagents, one per group of routes, and save the note. Nobody will be around to answer questions while this runs.
