---
id: AD-259
title: Decide how seiso treats conceptual wiki pages
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-15T04:45:15Z'
labels:
  - prior-art
milestone: m-8
dependencies:
  - AD-251
references:
  - docs/prior-art/2026-10-23-progressive-disclosure-knowledge-base.md#Verdict
  - >-
    docs/prior-art/2026-10-23-progressive-disclosure-knowledge-base.md#Limitations
    checked in source
  - >-
    backlog/tasks/ad-476 -
    Decide-whether-the-docs-sites-Markdown-should-conform-to-the-Open-Knowledge-Format.md
priority: medium
type: decision
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
seiso's page kinds are fixed (readme, howto, reference, runbook, agents, adr, plan, changelog, generated) with no explanation or concept kind. Choose a mapping for conceptual pages or record an exemption, and note seiso's false-positive rate on a real wiki, which the note could not verify. Done when the choice is recorded where the seiso gate is designed.

**Why it matters:** Unblocks adopting seiso as the convention gate.

**Why the developer:** Chooses between mapping and exempting; changes the page-kind convention
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-13: AD-476 ruled that docs/ pages carry an OKF type; AD-251's design relates those type values to seiso's kind values, so choose the mapping with them in view.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: e0dd7666-ec60-4d8b-8f57-a1be7081cb09
created: 2026-12-15T04:45:15Z

---

AD-251's pages design sets the knowledge base's page kinds (docs/intent/knowledge-base/pages/pages-design.md, Kinds): overview, design, spec, decision-record, prior-art, guide, explanation, reference, log. Pages carry them as type; how seiso's kinds relate to them (a mapping, an exemption, or adopting them) is this task's choice.

---
<!-- COMMENTS:END -->
