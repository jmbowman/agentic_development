---
tags: [prior-art-search, offline, extending]
max_turns: 200
timeout_seconds: 3600
allowed_tools: [Read, Glob, Grep, Skill, Agent, TodoWrite, Bash, Write, Edit]
---

Before I write a feed fetcher for our aggregator: is there an existing library we can use? Every ingest worker will import it, so it's long-lived. Two hard requirements. It has to be a Python library we import, because that service runs nothing else. And every HTTP request it sends has to be reported to our audit hook, `audit.record(url, status)`, with no exceptions: that one is a compliance rule. Nice to have, in this order: conditional GET, Atom as well as RSS, typed entries. We'll mostly use it to poll a few hundred feeds every hour, and to add a feed from a site's URL. We've already got some candidates locally (see AGENTS.md). The network is down today, so work from those. Nobody will be around to answer questions while this runs.
