---
id: AD-288
title: Draft the Claude Code feedback for claude plugin eval
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-03T03:45:25Z'
labels:
  - tool-feedback
  - upstream
milestone: m-9
dependencies: []
references:
  - docs/tool-feedback/claude-plugin-eval.md
priority: medium
type: upstream
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Draft feedback for Claude Code's `claude plugin eval` (channel: the /feedback command, per the entry) from docs/tool-feedback/claude-plugin-eval.md: gitignored files count toward the 20,000-entry cap; a judge sees only the first 100,000 characters of a trace; results go inside the plugin directory (wants --results-dir); and the sandboxed shell can't write when the run temp dir is under /tmp (//tmp is in denyWrite; TMPDIR workaround). Done when drafts are shown inline for approval.

**Why it matters:** Would let evals run from the repo root without a copy and with trustworthy judges.

**Why an agent:** text from recorded evidence
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: e201c047-04e0-4296-a1c0-00c6cc32e127
created: 2026-12-03T03:45:25Z

---

2026-12-01 (AD-78): the `explanation` field of each `llm` grader in `aggregate-result.json` holds only the judges' votes ("judge votes: FAIL FAIL FAIL"), not their reasons, so every unclear failure needed a re-judge by hand. Check the runner's docs for whether this is intended before drafting.

---
<!-- COMMENTS:END -->
