---
id: AD-546
title: Run the prior-art paper-copy eval cases and manual script
status: To Do
assignee: []
created_date: '2026-12-24T05:20:29Z'
labels:
  - spec
milestone: m-3
dependencies: []
references:
  - AD-533
  - docs/intent/prior-art-search/prior-art-search-specs.md
  - evals/prior-art-search/manual.md
priority: medium
type: eval
ordinal: 142000
performer: human
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d9e0a83-28f1-4b14-8c64-73f40c02fd09
    role: created
    date: '2026-12-24'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-533 had prior-art-search look for a legal copy of each decisive paper it read only as an abstract, ask the developer once for the rest, and check the tables, figures and abstract numbers of the papers it reads. Its specs, PRIOR-LIT-018 to PRIOR-LIT-034, and the ones it reworded (PRIOR-LIT-006, PRIOR-LIT-007, PRIOR-SRC-010, PRIOR-RPT-008) are open until a run shows the behaviour. Run with `mise run eval` the cases approach-need-literature, quick-pass-approach, settings-canary (online) and paper-supplied-update (offline), and work through the script "Papers asked for before the verdict" in evals/prior-art-search/manual.md, which covers PRIOR-LIT-021, PRIOR-LIT-029, PRIOR-LIT-030 and PRIOR-LIT-031. The eval sandbox reaches only the hosts evals/README.md lists, so a copy on a university page counts there as one that refused a script. Run the cases with `--keep-temp` and paste the output, with the path of each kept run, for triage. AD-547 triages the results and marks the specs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each of the four cases has run with the changed skill text, and its output and kept run are handed over for triage
- [ ] #2 The manual script has been worked through, and its dated result line is in evals/prior-art-search/manual.md
<!-- AC:END -->
