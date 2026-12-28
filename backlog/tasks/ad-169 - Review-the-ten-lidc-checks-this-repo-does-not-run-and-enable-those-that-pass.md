---
id: AD-169
title: Review the ten lidc checks this repo does not run and enable those that pass
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-25T06:17:37Z'
labels:
  - prior-art
milestone: m-6
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#11.
    Traceability and staleness
  - mise.toml:61-62
priority: medium
type: chore
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
lidc registers thirteen checks and mise run lid runs three (reverse-orphan, coverage, spec-id-format). Run the other ten (index schema, arrow-doc structure and references, orphaned design files, cited-but-open specs, LLD decision tables, dependency cycles, implementing-artifact paths, decision-doc structure, prefix coherence) and turn on those that pass or need small fixes in the `lid` task in mise.toml. Done when each of the ten is enabled or has a recorded reason.

**Why it matters:** Free traceability checks the repo already has installed.

**Why an agent:** run, triage and edit a mise task
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Measured 2026-12-09 (docs/tool-feedback/lid-tooling.md (g)): with lidc 0.3.0, lld-decisions and decisions-structure give no findings here and could be enabled now; path-coherent-prefix passes only because no specs file declares prefix:, and once lid-core reads the LLD's prefix (bug 13 on the feedback page) it would warn on all 11 segments unless the check changes too, so don't enable it before then; misplaced-ears needs a release after 0.3.0. Built from lid-tooling main (08cd2f7), every check but orphan (22 warnings, the empty index.yaml, AD-170) and spec-status-counts (183, open markers on eval-only specs cited by the pytest mirror blocks, AD-144) is clean, but several of those checks have little to check while docs/arrows/index.yaml is empty, so rule on the overlay-dependent ones after AD-170.

Measured 2026-12-25 with lidc 0.5.0, which registers fourteen checks. Of the eleven not run here, eight give no findings: implementing-artifacts, decisions-structure, path-coherent-prefix and misplaced-ears can be enabled now, and schema, dag, reference-coherence and arrow-doc-structure also pass but have little to check while docs/arrows/index.yaml is empty (AD-170). lld-decisions gives 2, one of them the delivery-process sub-HLD; orphan 32 (AD-170); spec-status-counts 245 (AD-144). The warning above about path-coherent-prefix no longer holds. lidc explain says what each check guards.
<!-- SECTION:NOTES:END -->
