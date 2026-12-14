---
id: AD-471
title: >-
  Stage the open-design-question and save-check conditions that no prior-art
  eval case reaches
status: To Do
assignee: []
created_date: '2026-12-09T01:18:33Z'
labels: []
milestone: m-3
dependencies:
  - AD-438
references:
  - docs/intent/prior-art-search/prior-art-search-design.md
  - docs/intent/prior-art-search/prior-art-search-specs.md
  - evals/prior-art-search/gap-comparison/case.yaml
priority: low
type: eval
ordinal: 100000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: cc1fc8c8-2334-4a49-9d67-52b351f46104
    role: created
    date: '2026-12-08'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-438 added rules to the prior-art-search skill whose conditions no offline single-prompt eval case stages, so their specs can only be marked when a run happens to meet them (the design's Testing section, Nominal coverage): PRIOR-CLS-022's clause for a near-fit size that waits on an open design question; PRIOR-CLS-028's clause for a gap whose class turns on one; PRIOR-CLS-056's and PRIOR-RPT-011's clauses for a gap whose routes turn on one; PRIOR-CLS-057 (a choice the developer makes during the run, which needs an interactive run or a manual script); PRIOR-CLS-055's clause for a choice the host's design already records (the gap-comparison fixture records none); the check after updating a saved note, which PRIOR-SAVE-010 names and PRIOR-SAVE-011 and PRIOR-SAVE-015 inherit (no case updates a saved note); PRIOR-SAVE-012 (a passage cut back to a question) and PRIOR-SAVE-013 (a correction that returns to an earlier step), which arise only when the agent slips; and PRIOR-SAVE-014 (a correction in a quick pass that saves a note). The gap-comparison case stages only a question that bears on a cost (AD-438): adding a gap whose routes turn on a question there would clash with the route its graders expect for the kept candidate. Stage these in a new offline case or a manual script, or record why a spec stays nominal, so each can be marked.
<!-- SECTION:DESCRIPTION:END -->
