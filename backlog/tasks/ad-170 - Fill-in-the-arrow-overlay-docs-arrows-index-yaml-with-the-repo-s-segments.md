---
id: AD-170
title: Fill in the arrow overlay docs/arrows/index.yaml with the repo's segments
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-25T06:17:38Z'
labels:
  - prior-art
milestone: m-6
dependencies:
  - AD-216
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#11.
    Traceability and staleness
  - docs/arrows/index.yaml
priority: medium
type: chore
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/arrows/index.yaml still has `arrows: {}`, so lidc's overlay-dependent checks have nothing to report and an impact query would have no segments. Add the repo's arrow segments (one per leaf LLD under docs/intent/) in lidc's schema. Done when `lidc check` accepts the overlay and the segments match the docs/intent folders. docs/intent/delivery-process/ is a sub-HLD node (prefix DLV, owning no specs), not a segment: the overlay records it as the parent of the leaves written beneath it.

**Why it matters:** Enables overlay checks and the future impact query.

**Why an agent:** structured file derived from existing docs
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-25, lidc 0.5.0: with no segments here, lidc next-id and lidc specs --segment fail with segment not found, and lidc impact names the specs a file cites but no segments or dependents. LID 1.5.0 derives blocks and blockedBy from the Relies on sections, so do this after AD-555.
<!-- SECTION:NOTES:END -->
