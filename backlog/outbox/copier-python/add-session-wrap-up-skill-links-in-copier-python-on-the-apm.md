---
title: Add links for the three new skills in copier-python on the apm bump PR
status: To Do
assignee: []
created_date: '2026-11-16'
labels:
- surfaced
references:
- docs/high-level-design.md#Key Design Decisions (Template skills are pinned by the template)
- copier-python:docs/high-level-design.md:87
- copier-python:docs/intent/baseline-files/baseline-files-design.md:213
- copier-python:template/.claude/skills/
priority: medium
type: feature
performer: agent
agent_tier: moderate
effort: S
external_blockers:
- github.com/jmbowman/agentic_development#AD-22
priority_set_by: agent
target: github.com/jmbowman/copier-python
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A skills package release that adds a skill needs a hand edit to the template's links on Renovate's apm bump PR (HLD: 'APM doesn't create the links'). agentic_development v0.4.0 adds three: `delivery-loop`, `session-wrap-up` and `task-tracker`. For each, add `template/.claude/skills/<name>` and `template/.agents/skills/<name>`, both links to `../../.config/copier-python/.claude/skills/<name>`, beside the existing prior-art-search and LID links: `test_template_links_each_skill` fails until every locked skill has both. The links to the rules that `delivery-loop` and `prior-art-search` ship are separate work (the draft that loads the delivery-loop core), and no current test requires them. Check whether the release's subagent-notes hooks or the harvester need baseline support (baseline-files deferred item 6). Done when the bump PR's CI passes and it merges.

**Why it matters:** Consumers get the three skills without installing the plugin by hand.

**Why an agent:** a mechanical link and test update on an existing PR branch

**Filed by:** an agent session in agentic_development, 2026-11-16. The receiving repo sets its id and priority.
<!-- SECTION:DESCRIPTION:END -->
