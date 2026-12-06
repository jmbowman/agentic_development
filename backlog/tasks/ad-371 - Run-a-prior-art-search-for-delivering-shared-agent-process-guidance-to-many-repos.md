---
id: AD-371
title: >-
  Run a prior-art search for delivering shared agent process guidance to many
  repos
status: Done
assignee: []
created_date: '2026-11-27T21:43:12Z'
updated_date: '2026-12-06T07:07:19Z'
labels: []
milestone: m-6
dependencies: []
references:
  - docs/decisions/review-wave-stopping.md
  - docs/prior-art/2026-11-10-agentic-development-process-synthesis.md
  - docs/prior-art/2026-12-06-shared-guidance-delivery.md
priority: high
type: search
ordinal: 58000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 291b3b59-617c-4179-adfc-3ebe1bfe3b37
    role: created
    date: '2026-11-27'
  - agent: claude-code
    id: c742aa7d-7a9e-4b95-aaaa-74df85e50e84
    role: finished
    date: '2026-12-06'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
This repo's development process (LID, review waves and the rest of the synthesis's lifecycle) is meant for every repo built from its templates, such as copier-python, not only this one. Skills that agents must choose to load are rarely used unless an instruction file such as AGENTS.md points at them, and hand-maintaining each repo's instruction file does not scale. The process synthesis (docs/prior-art/2026-11-10-agentic-development-process-synthesis.md) does not cover this. Search for tools and methods that let shared process guidance be authored once, reach many repos by version (through a template or a package), be used by agents by default without relying on a skill triggering itself, coexist with each repo's own instructions, and work in cloud sessions. Leave the mechanism open. Include LID's own pattern (a skill plus a directive block that /update-lid writes into each repo's instruction file) as a candidate, and read the AGENTS.md and skill-disclosure papers AD-276 lists. Done when a docs/prior-art/ note classifies the candidates under the prior-art-search skill's rules.

**Why it matters:** The process component cannot be planned without knowing how its guidance reaches and is used in consumer repos.

**Why an agent:** a prior-art-search skill run; the developer approves scope and cost
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Full-method prior-art search, saved as docs/prior-art/2026-12-06-shared-guidance-delivery.md. Verdict: blend. A copier template renders a template-owned, committed rule file that Claude Code loads at launch (under .claude/rules/). The guidance text is authored in the skills package beside the skills it names. A medium sync step on each template repo's Renovate apm branches copies it at the locked commit, with a test that the two match. A repo overriding one shared rule goes through copier questions. The blend departs from HLD tenet 9 (same-every-session guidance in AGENTS.md), which AD-372 must rule on: amend the tenet, or hold it, and then APM compile with a managed section is the in-stack base. rulesync meets H1-H3 natively (H2 from its docs) and H4 with one setting. ai-rulez meets them with medium additions for its update path and a hand-written CLAUDE.md. Both add a second package manager outside Renovate and own root instruction files by default. APM compile managed sections need medium additions in every consumer: the managed-section setting is ignored under --root at 0.35.1 and 0.39.4. A repo's SessionStart hooks do not run in project cloud threads or multi-repo cloud sessions. Read 8 of the AD-276 leads in full and classified 57 papers. They report rules that load by themselves being used while optional skills often aren't; always-loaded text being followed imperfectly and at a cost, with no clear length effect; and parallel copies diverging. What goes in the always-loaded file is left to AD-372. The strongest alternative, APM install to .claude/rules/, is not close. It needs no custom piece. But every consumer needs an install-and-commit step (the deciding cost), a new repo needs an onboarding step to have rules before its first template update, and it rests on an unread APM package-type question. Reviewed in a review-wave loop (see docs/review-log/2026-12-06-prior-art-guidance-delivery.md). Feeds the ruling in AD-372.
<!-- SECTION:FINAL_SUMMARY:END -->
