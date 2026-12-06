---
id: AD-307
title: Refresh the tool-feedback index and version lines
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-06T04:35:37Z'
labels:
  - surfaced
milestone: m-9
dependencies: []
references:
  - docs/tool-feedback/README.md:14
  - docs/tool-feedback/lid.md:3
  - docs/tool-feedback/renovate.md
priority: medium
type: docs
performer: agent
agent_tier: fast
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Surfaced: docs/tool-feedback/README.md summarizes claude-plugin-eval as two items (gitignored cap, results directory) but the page has four (it also holds the 100,000-character trace cut and the /tmp sandbox write denial); docs/tool-feedback/lid.md says 'in use at v1.4.5' while the repo has updated LID to 1.4.6 (5c20e2f); docs/tool-feedback/renovate.md does not mention the custom regex manager in .github/renovate.json that already bumps the fork's git pin. Correct the README line and these entries. Done when the index matches each page.

**Why it matters:** Keeps the single place that tracks pending upstream feedback accurate.

**Why an agent:** documentation correction against recorded facts
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Also (deferred from the repo-setup review, 2026-12-05): add the two entries added that day to the README index, APM entry 2 (a frozen install that cannot switch to a native plugin blames files that do not exist) and the Renovate apm manager entry (object-form dependencies skipped silently); and fix renovate.md line 3, whose intro says every item came from PEP 723 planning and was read in 44.212.0, the pinned version, which the apm-manager entry (read in 45.12.1) and the current pin make false.
<!-- SECTION:NOTES:END -->
