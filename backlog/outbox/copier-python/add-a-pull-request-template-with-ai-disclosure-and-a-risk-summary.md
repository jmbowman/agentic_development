---
title: Add a pull request template with AI disclosure and an agent-written risk summary
status: To Do
assignee: []
created_date: '2026-12-09'
labels: []
references:
- https://github.com/jmbowman/agentic_development/blob/main/docs/wiki/success-stories/README.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/wiki/success-stories/orca.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/wiki/success-stories/jdx.md
- https://github.com/jmbowman/agentic_development/blob/main/docs/prior-art/2026-12-09-agentic-success-stories.md
priority: low
type: feature
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
target: github.com/jmbowman/copier-python
sessions:
  - agent: claude-code
    id: f80bed8e-2f54-48ef-93c5-4a29ac4d5c23
    role: created
    date: '2026-12-09'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Four of the ten projects profiled in agentic_development's success stories have a written rule that AI involvement be disclosed where reviewers see it: jdx's repos end every AI-assisted PR, comment and issue with a line naming the tool, model and version; roborev requires the agent and model on every commit and PR; Absurd asks contributors to state the extent of AI help so reviewers can judge how much scrutiny to apply; Adminer has contributors credit AI with a commit trailer. Two more disclose without a written rule (Simon Willison's agent commits carry a trailer) or at product level only (Pagecord). Orca's PR template also asks the author's coding agent for a short risk summary (platforms, performance, security). In a study of 281 open-source AI policies, 67.3% required high human involvement (arXiv 2609.07542, "We Permit the Use of AI, but…", abstract only), and projects that adopted an AI contribution policy were associated with better code quality and review, with transparency and responsibility policies doing best (arXiv 2608.03329, "Making AI Visible, Not Vanished", abstract only). copier-python's rendered repos have no pull request template. Add one that asks for the disclosure line and an agent-written risk summary, kept short enough that authors fill it in.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A rendered repo has a pull request template asking for an AI disclosure line (tool, model and version, or "none") and a risk summary
- [ ] #2 The template's sections are checked by a test of the rendered output
<!-- AC:END -->
