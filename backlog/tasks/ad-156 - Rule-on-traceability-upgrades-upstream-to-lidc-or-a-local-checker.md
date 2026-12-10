---
id: AD-156
title: 'Rule on traceability upgrades: upstream to lidc or a local checker'
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-09T01:03:38Z'
labels:
  - open-question
milestone: m-6
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#Tensions
    and open questions for the developer
  - docs/tool-feedback/lid-tooling.md
priority: medium
type: decision
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Synthesis Decision 5: file the three lidc bugs and the small proposals first (recording them in docs/tool-feedback/ per project rules), use the response as the test of whether upstream is alive, talk to Habeas Codicem's author before fixing a staleness design, and keep any local check a separate script that reads lidc's JSON, not a patched binary. The developer decides, including the agreed quiet period before asking LID's author where lidc should live.

**Why it matters:** Unblocks staleness and runner-proven coverage work.

**Why the developer:** choosing upstream versus local fork is the developer's call
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Upstream responded (checked 2026-12-08): after docs/tool-feedback/lid-tooling.md was shared with the maintainer, they filed its bugs among lid-tooling issues #68 to #79 on 2026-12-07, most with a plan, and the repo took 62 commits on 2026-12-07 and 08. The responsiveness test this ruling waits on has its answer; the enhancements are still unfiled (AD-147, AD-148).
<!-- SECTION:NOTES:END -->
