---
id: AD-279
title: Obtain the two paywalled ADR papers
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-12T04:40:47Z'
labels:
  - prior-art
milestone: m-8
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-06-decision-records-and-lid.md#Worth retrieving
    manually
priority: low
type: chore
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 1e76aed8-5314-4f7f-824c-84244b320ffe
    role: finished
    date: '2026-12-11'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Retrieve Santana et al. 2026, 'Architecture Decision Records: Adoption, Impact, and Developer Engagement' (DOI 10.1109/icsa66085.2026.00040; IEEE refused scripted downloads; routes: IEEE Xplore pay-per-article, library or author request) and Ahmeti et al. 2024, 'Architecture Decision Records in Practice' (DOI 10.1007/978-3-031-70797-1_22; paywalled; Springer, library or interlibrary loan or author request). They bear on the status-field and acceptance questions and on whether decisions belong beside design docs.

**Why it matters:** Firms up two abstract-only claims about LID's no-status choice.

**Why the developer:** obtaining papers
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-11: The developer supplied both papers from a library visit. Each was read in full, and the decision-records note was updated.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Santana et al. 2026 and Ahmeti et al. 2024 were read in full from copies the developer supplied. docs/prior-art/2026-11-06-decision-records-and-lid.md now has both rows marked read in full, and its "Worth retrieving manually" list is None. Santana: the 63% figure appears only in the abstract, and the authors read it as skipped deliberation, so the note no longer cites it as support for merge-as-acceptance. Ahmeti: practitioners preferred keeping records with the code and joined to the system docs (self-reported), now cited as weak support for placing decisions with the design node. No verdict or decision changed.
<!-- SECTION:FINAL_SUMMARY:END -->
