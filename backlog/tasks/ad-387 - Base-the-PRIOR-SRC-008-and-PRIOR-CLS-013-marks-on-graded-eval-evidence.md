---
id: AD-387
title: Base the marks of prior-art specs this change edited on graded eval evidence
status: To Do
assignee: []
created_date: '2026-11-30T13:13:11Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - PRIOR-SRC-008
  - PRIOR-SRC-010
  - PRIOR-CLS-013
  - PRIOR-LIC-007
  - PRIOR-LIC-011
  - evals/prior-art-search/absence-claims/case.yaml
priority: low
type: chore
ordinal: 65000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 70edc34e-2a3a-4ac7-9644-d1b762d9e41b
    role: created
    date: '2026-11-30'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
This change reopened PRIOR-SRC-008 (subagents return only evidence, ledger, paper and undone records, and the matrix and ledger are built only from them) and added a listing clause to PRIOR-CLS-013. AD-386 marks PRIOR-SRC-008 from absence-claims, but that case neither cites it nor grades its main clause; AD-84 marks PRIOR-CLS-013 from four cases, none of which has an absence listing, so its new clause is graded only by absence-claims. Either cite PRIOR-SRC-008 in absence-claims and add a record-only clause to its listing-records grader, or move the mark to a case that grades it (paper records need a case with literature subagents); and make AD-84 wait for absence-claims before marking PRIOR-CLS-013, or move that mark to AD-386. Found by review wave 2 of the AD-339/AD-324 change.

The same applies to PRIOR-LIC-007's comparison clause and to PRIOR-LIC-011 outside the full method: the quick-pass and lock-refresh-full license-depth graders check only the whole read. Make AD-75 and AD-84 mark the comparison clause only once a case grades the comparison, or add it to the quick-pass license-depth grader (found by review wave 3).

PRIOR-SRC-010 too: AD-81 marks it once the settings cases pass and AD-84 says settings-canary checks it, but those cases grade only the access-settings and untrusted-content rules in subagent briefs, and absence-claims grades only the absence-claim, budget and undone-record rules. No case checks that briefs carry PRIOR-CLS-013, PRIOR-SRC-009, -011, -021, -022, -023, PRIOR-SRCH-009, -021 or PRIOR-LIC-007 and -011. Make AD-81 and AD-84 leave the mark to AD-386, and either add those rules to a brief grader (absence-claims' listing-records is the cheapest) or mark only what a case grades (found by review wave 4).
<!-- SECTION:DESCRIPTION:END -->
