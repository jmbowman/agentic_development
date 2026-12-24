---
id: AD-542
title: Fold the AD-412 review loop's lessons into the delivery-loop skill
status: To Do
assignee: []
created_date: '2026-12-24T01:17:41Z'
labels:
  - loose-end
milestone: m-6
dependencies: []
references:
  - docs/review-log/2026-12-23-prior-art-prose-rule-enforcement.md
priority: medium
type: docs
ordinal: 140000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 287f2bdb-5703-44ca-bdb4-b7676be64e10
    role: created
    date: '2026-12-24'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-412's seven review waves (tmp/review-waves/prose-rule-enforcement/, docs/review-log/2026-12-23-prior-art-prose-rule-enforcement.md) turned up review-loop friction the delivery-loop skill's rules don't yet cover:
- a triage fix that states a check was ruled without running it, and failed on the current tree; triage should run a fix's stated check against the current tree before accepting it;
- a fix copied word for word from a reviewer's suggestion closed no real gap and needed another wave; check such a fix against the method, not only against the suggestion;
- a brief focused on the last wave's batch hid a standing mismatch in the rows beside it; batch-focused briefs should still ask reviewers to check adjacent rows;
- a subagent edited files with sed -i despite the no-shell-edits rule; a brief that has a subagent write files should say to use the Write or Edit tool, not sed -i, jq >> or redirection;
- reviewers listed home-directory state to confirm a cache path that the repo's mise.toml already showed; briefs should point subagents at the repo's config instead.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The delivery-loop skill's triage guidance says to run a fix's stated check against the current tree before accepting it, and to check a fix taken from a reviewer's wording against the method
- [ ] #2 Its brief guidance covers adjacent rows in batch-focused waves, the Write/Edit tools for subagent file writes, and the repo's config over home-directory state
<!-- AC:END -->
