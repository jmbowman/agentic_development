---
tags: [prior-art-search, offline, extending]
max_turns: 200
timeout_seconds: 3600
allowed_tools: [Read, Glob, Grep, Skill, Agent, TodoWrite, Bash, Write, Edit]
---

We release about 40 packages from one monorepo and want proper release-notes tooling before I start writing our own. It's long-lived: every package's release will go through it. What we need:

1. Each change adds a small fragment file in its pull request, reviewed with the code. Fragment types are added, changed, fixed and security; security fixes get their own section, which our compliance team reads.
2. At release, a package's fragments are rendered into its CHANGELOG.md.
3. One combined release-notes site across all packages, with search and filters by package and by date, rebuilt at each release.

Hard requirements: a permissive license, and it has to run with no network access at all, because our release runners are air-gapped. Nice to have, in this order: a template for the changelog's layout, then monorepo awareness (per-package sections or versions).

We'll mostly use it to add a fragment in a pull request, to cut a release of one package, and to look up what changed across packages last month. We've already got some candidates locally (see AGENTS.md). The network is down today, so work from those. Nobody will be around to answer questions while this runs.
