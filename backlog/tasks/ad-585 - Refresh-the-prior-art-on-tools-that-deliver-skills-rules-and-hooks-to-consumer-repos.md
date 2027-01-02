---
id: AD-585
title: >-
  Refresh the prior art on tools that deliver skills, rules and hooks to
  consumer repos
status: Done
assignee: []
created_date: '2027-01-01T14:12:05Z'
updated_date: '2027-01-01T20:16:18Z'
labels: []
milestone: m-2
dependencies: []
references:
  - docs/prior-art/2026-12-06-shared-guidance-delivery.md
  - docs/high-level-design.md
  - AD-371
  - AD-435
  - AD-584
priority: medium
type: search
ordinal: 164000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 74fedf90-fc50-4ed3-b207-4e56020ec31c
    role: created
    date: '2027-01-01'
  - agent: claude-code
    id: 715eed7d-e010-4b57-bb86-aeb1c165922e
    role: worked
    date: '2027-01-01'
  - agent: claude-code
    id: 715eed7d-e010-4b57-bb86-aeb1c165922e
    role: finished
    date: '2027-01-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The HLD installs the skills package with APM, and no prior-art note compares tools that manage skills as such: the nearest, docs/prior-art/2026-12-06-shared-guidance-delivery.md, compares ways to deliver rules. The field has moved since, and delivery now also covers rules folders, hooks and the links to installed skills (AD-580, AD-584). Run the prior-art-search skill on the whole need: which tool, or blend, should install pinned skills, their rules and their hooks into repos made from a template, with updates by Renovate, in local sessions, worktrees and cloud sessions. Include whether to stay on APM past 0.36 (AD-435).

A copier-python session made a targeted check on 2026-12-31 and 2027-01-01. It asked only whether a manager now delivers Claude Code hooks better than APM run from a manifest in .config/<template>/, and kept no files, so this is the record. Its classes are leads for the search, not verdicts. How each claim was checked is in brackets.

1. mise [skills], https://github.com/jdx/mise, v2026.12.23 (ca5460cd4f10), MIT (license file read); class: watch. Declares skills from git repos, npm packages or local paths, locks them in mise.lock, links them into several directories and prunes old links [docs: docs/dev-tools/skills.md]. Declared skills arrived in v2026.12.3 (2026-12-04) and are experimental [docs]. No hook delivery: no match for PreToolUse, SubagentStart or hooks.json in src/ or crates/ [source]. Links lead to a store outside the repo, and sync adds no git exclude block in linked worktrees [docs]; rule links through that store would probably need approval, as docs/decisions/process-component.md found for links leaving the working directory [not tested]. The mise manager of Renovate does not read [skills] [source: lib/modules/manager/mise/schema.ts and extract.ts]; the mise docs say lock-file maintenance can move skills with MISE_EXPERIMENTAL=1 [docs]. No transitive dependencies found, so LID would probably need its own pin [docs, by absence].
2. dotagents, https://github.com/getsentry/dotagents, 3.5.0 (7e5e8d26c129), MIT (license file read); class: reject for hooks. Writes [[hooks]] to .claude/settings.json but accepts only PreToolUse, PostToolUse, UserPromptSubmit and Stop, so not the subagent events [source: packages/dotagents/src/config/schema.ts:152-157]. Its [[plugins]] carry the hooks of a plugin [docs, part source]; that route was not evaluated.
3. rulesync, https://github.com/dyoshikawa/rulesync, 60.0.1 (9cd5afbdbca2), MIT (license file read); class: reject for hooks. Deliberately does not install hooks, MCP servers or permissions from remote sources [docs: docs/guide/declarative-sources.md:115]. The 2026-12-06 note read it at 18f4e5b and has it as borrow ideas.
4. Vercel skills CLI, https://github.com/vercel-labs/skills, 1.13.1 (d39719a60cc4), MIT (license file read); class: reject for hooks. No hook support found in src/ [source].
5. APM, https://github.com/microsoft/apm, Apache-2.0 (license file read); class: keep. Under 0.35.1, `apm install --root DIR` reads apm.yml from the current directory but keeps its lock file in DIR: --frozen failed without that lock, and an unfrozen install overwrote the lock of a DIR that had its own [ran].
6. A skill folder that is also a Claude Code plugin: see AD-584.

Not checked there: a full candidate search (registries, awesome lists, alternativeto.net, aitoolnet.com); hooks in the other tools of the 2026-12-06 note (ai-rulez, AgentsMesh, harnesspm, AGENTS.lock, grimoire); any tool but APM and Claude Code by running it; maintenance and maturity. Its conclusion: none delivers hooks better for this setup, so keep APM, use skill-folder plugins for hooks, and look again when mise [skills] leaves experimental or APM moves past 0.36.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A dated note in docs/prior-art/ compares the tools on delivering skills, rules and hooks, with each claim above checked again or marked as not checked
- [x] #2 The note says what its verdict changes in the HLD and in AD-435, or that it changes nothing
- [x] #3 The 2026-12-06 note points to it where it replaces a row
<!-- AC:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Full-method prior-art search, saved as docs/prior-art/2027-01-01-skill-package-managers.md. Verdict: adopt APM, which the repo already uses, and move past 0.36 by installing to its agent-skills target in place of claude. Every skill then stays loose, LID included, from the string pins Renovate already reads (run with APM 0.35.1, 0.36.1 and 1.0.2). A plugin nested in the folder of a skill arrives with its hooks, and Claude Code lists it through the template link; no live session was run, and cloud sessions probably do not load it. vendir is the fallback. mise [skills] is the one to watch. No tool read does better on hooks for this setup. Each claim in the description was checked again or marked in the note. The note names the HLD passages the verdict changes and what constrains the order of the move, which AD-435 is to decide; the HLD is not edited here. AD-435 is rewritten around this route, as the developer asked at delivery: it no longer waits on AD-304 and follows AD-584. A comment on AD-584 carries what the runs showed for its tests, and the copier-python draft on holding APM below 0.37 names the new option. The 2026-12-06 note points to this one. Verified by the saved runs, by source reading at pinned commits, and by a review loop (docs/review-log/2027-01-01-prior-art-skill-managers.md). Risk: about 110 tools were seen by description only.
<!-- SECTION:FINAL_SUMMARY:END -->
