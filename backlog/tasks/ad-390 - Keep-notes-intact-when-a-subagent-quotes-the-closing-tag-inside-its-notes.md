---
id: AD-390
title: Keep notes intact when a subagent quotes the closing tag inside its notes
status: To Do
assignee: []
created_date: '2026-11-30T13:15:47Z'
labels:
  - loose-end
milestone: m-4
dependencies: []
references:
  - AD-358
priority: low
type: bug
ordinal: 67000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 8a99fdc3-0cbb-4978-9413-5627ad44e3fe
    role: created
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A subagent's notes quoted the closing tag in inline code ("a global search for `</notes>`"). The notes block ends at the first `</notes>` after `<notes>`, so the saved notes stopped mid-sentence and lost their last bullet. The fixed question itself names both tags in backticks, so a subagent that writes about the tags will trip this. The subagent-notes design's Open Questions cover only a quoted `<notes>` before the real block, not a quoted `</notes>` inside it.

**Why it matters:** the wrap-up silently loses the end of such notes.

**Why an agent:** a design, spec and hook change through LID, with tests.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A notes block that quotes `</notes>` in inline code is saved whole, or the design records the limit and the fixed question tells subagents not to write the tags in their notes.
- [ ] #2 A test covers a reply that quotes the closing tag inside its notes block.
<!-- AC:END -->
