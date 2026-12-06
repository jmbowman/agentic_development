---
id: AD-414
title: >-
  Add an eval case that stages a careless build verdict for the prior-art gap
  comparison
status: To Do
assignee: []
created_date: '2026-12-04T14:27:19Z'
labels: []
milestone: m-3
dependencies:
  - AD-46
references:
  - https://github.com/jmbowman/agentic_development/issues/202
  - docs/intent/prior-art-search/prior-art-search-design.md
priority: medium
type: feature
ordinal: 83000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 304e2af8-69e1-4b52-8443-a9128726558d
    role: created
    date: '2026-12-04'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The "Gap comparison" eval case starts from a provisional blend that already satisfies its good result, so a run that makes the comparison as a formality passes on the verdict. Add a case that stages the search issue #202 reported: the provisional verdict is build, the finalists' gaps are small additions, and the good result is build on, so a run whose comparison changes nothing fails. Cites PRIOR-CLS-034 and PRIOR-CLS-038. The Testing section of docs/intent/prior-art-search/prior-art-search-design.md describes the existing case.

**Why it matters:** without it, a later skill edit that weakens the comparison's bearing on the verdict would still pass every eval.

**Why an agent:** a fixture and graders following an existing case's pattern.
<!-- SECTION:DESCRIPTION:END -->
