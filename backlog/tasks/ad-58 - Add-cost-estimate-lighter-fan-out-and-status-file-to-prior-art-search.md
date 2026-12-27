---
id: AD-58
title: Add cost estimate, lighter fan-out and status file to prior-art-search
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-27T22:08:47Z'
labels:
  - issue
milestone: m-3
dependencies: []
references:
  - https://github.com/jmbowman/agentic_development/issues/155
  - skills/prior-art-search/SKILL.md
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Issue #155: before fanning out subagents, estimate cost and offer a lighter fan-out; keep a status file (scope, decisions, files, next steps) so a fresh session can resume; when a usage cap forces a stop mid-round, a wrap up within about 8 calls, flush records, list what is left message worked. Add these to SKILL.md with spec and test. Round 1 on five parallel subagents cost about 1.1M tokens.

**Why it matters:** Searches become cheaper to plan and resumable.

**Why an agent:** skill text edit
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code 581f3e60-1a92-497f-a76b-e9b092bab173
created: 2026-12-27T22:08:47Z

---

From the AD-90 search (2026-12-25): a usage limit can end subagents with no warning, so a message asking them to wrap up comes too late. The three search agents running when the limit was reached had saved no records of their current round. When the limit reset they were resumed with their context and wrote down what they had found, but a session that could not resume them would have lost the round. So have each search agent append its records to disk after each part of its work, whether or not a cap is expected.

---
<!-- COMMENTS:END -->
