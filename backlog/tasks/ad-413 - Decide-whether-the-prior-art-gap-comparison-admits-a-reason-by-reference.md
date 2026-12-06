---
id: AD-413
title: Decide whether the prior-art gap comparison admits a reason by reference
status: To Do
assignee: []
created_date: '2026-12-04T14:27:15Z'
labels: []
milestone: m-3
dependencies:
  - AD-46
references:
  - docs/intent/prior-art-search/prior-art-search-design.md
  - docs/intent/prior-art-search/prior-art-search-specs.md
priority: low
type: decision
ordinal: 82000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 304e2af8-69e1-4b52-8443-a9128726558d
    role: created
    date: '2026-12-04'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
When a build verdict stands over many finalists, the gap comparison (PRIOR-CLS-036, PRIOR-CLS-038) owes each finalist with an additive gap its own reason, resting on its own classified gaps, and each classification is a source read or an absence listing. A review of the AD-46 intent (wave 3) estimated 17 to 50 classifications for a search with twelve finalists whose verdict stays build. Decide whether a finalist whose unmet requirements include all those of one already set aside on the size of its additions may be answered by reference to it, with its gaps reported as not classified. Decide after a real search or a replay shows how many classifications a standing build verdict takes. See the Decisions row "How far the gap comparison classifies" in docs/intent/prior-art-search/prior-art-search-design.md.

**Why it matters:** bounds the cost of the longest searches without letting finalists be skipped.

**Why the developer:** a choice between cost and how much of the comparison is evidence.
<!-- SECTION:DESCRIPTION:END -->
