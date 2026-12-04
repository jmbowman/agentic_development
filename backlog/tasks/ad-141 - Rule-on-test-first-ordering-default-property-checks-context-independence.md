---
id: AD-141
title: 'Rule on test-first: ordering default, property checks, context independence'
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-04T12:47:03Z'
labels:
  - open-question
milestone: m-6
dependencies: []
references:
  - >-
    docs/prior-art/2026-11-10-agentic-development-process-synthesis.md#Tensions
    and open questions for the developer
  - >-
    https://github.com/stablyai/orca/blob/main/docs/agents-md-refs/test-antipatterns.md
  - docs/wiki/success-stories/orca.md
  - docs/decisions/test-first.md
priority: high
type: decision
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 2fa720f4-077d-48bd-951c-cea33604fab4
    role: finished
    date: '2026-12-04'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Synthesis Decision 2 asks whether test-first is an ordering rule or a property of the result. The recommendation has three parts: keep order as LID's default in prose with no edit-time enforcement; enforce properties mechanically (added tests fail on the base tree, the green survives a source-only re-run, citing tests ran and passed); get independence by context with a test-writing subagent that never sees the implementation, and trial the testable-design-then-parallel variant. Done when the developer rules on each part.

**Why it matters:** Gates the test-evidence slice and the independence-by-context work.

**Why the developer:** chooses between readings of intent
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 27e13044-1d02-40c4-90d7-0134d1214b1d
created: 2026-11-23T11:17:00Z

---

Prior art for the property checks: Orca keeps a test only if it fails when the change is reverted, hardcodes its expected values (never computed by production code), and runs at the one layer that owns the behavior, and bans a list of anti-patterns (docs/wiki/success-stories/orca.md, practice 4). Its default of adding no tests conflicts with LID's tests-first rule, so the criteria are what carry over.

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Ruled, recorded in docs/decisions/test-first.md and linked from the HLD's Key Design Decisions. Order: failing tests first stays LID's prose default for slices that don't use the variant, with no edit-time enforcement; Probity is ruled out for test order only, and the developer's interest in it for other prose rules is AD-412. Properties: checks of the result prove each added test failed on the base tree, counting only a runner-reported failure (AD-181), the green survives a source-only re-run (AD-182), and citing tests ran and passed (AD-190, AD-189, AD-156). Independence: slices that add tests and code use a testable design, then test and implementation agents in parallel, adopted on real slices with a per-slice record and keep-or-drop rule written in advance, not after a formal three-arm trial. Cascade: AD-185 rescoped to write the procedure, its AGENTS.md rule (governing over LID's tests-first dispatch gate for those slices) and the record and rule; AD-184 rescoped to briefs for the variant's roles, after AD-185; AD-186 became the developer's keep-or-drop ruling; AD-187 gated on that ruling; AD-181 and AD-182 point at the decision and retire the procedure's by-hand checks; AD-159 carries the HLD's planned components and line 42; AD-142 commented. Verified by five review waves (docs/review-log/2026-12-04-test-first.md). Risk: no controlled comparison, so a gain or loss is judged against the rule written in advance.
<!-- SECTION:FINAL_SUMMARY:END -->
