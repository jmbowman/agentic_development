---
id: AD-501
title: >-
  Decide whether the prior-art skill asks for decisive abstract-only papers
  before the verdict
status: To Do
assignee: []
created_date: '2026-12-14T04:32:09Z'
updated_date: '2026-12-24T01:38:51Z'
labels:
  - inference
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-12-09-useful-docs-site-graph-views.md
priority: medium
type: decision
ordinal: 101000
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 786845d7-ef32-4b71-b4e6-122a29991978
    role: created
    date: '2026-12-13'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Inference from the AD-460 search, not checked. The prior-art skill lists abstract-only papers under "Worth retrieving manually" only in the saved note, after its review loop. In AD-460 the developer then supplied eight of them. Their full texts corrected the note's claims about six of them and changed three verdict items: kind labels instead of type filters, text similarity in the Related section, and the overview's form. That came after the review loop had already stopped. Asking for the papers the verdict's reasoning rests on before the verdict is written might catch such overstatements earlier, at the cost of a stop for the developer. Rule on whether the skill should ask, and when.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The ruling is recorded in the prior-art-search skill's design or in this task's final summary
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 1d8d2a34-b725-484d-8130-ff5f883ed650
created: 2026-12-24T01:38:51Z

---

New evidence from the human-review search (docs/prior-art/2026-12-19-human-review-across-the-process.md): the developer supplied six papers in four batches after the delivery checkpoint. Each batch was a change asked for at a stop, so each restarted the review loop (eight more waves, restarts 1-4 in docs/review-log/2026-12-21-prior-art-human-review.md), and each batch corrected at least one overstated claim. Asking for the papers the verdict rests on in one batch, before the verdict or at least before the loop, would have needed one loop.

---
<!-- COMMENTS:END -->
