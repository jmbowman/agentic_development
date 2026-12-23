---
id: AD-424
title: Triage the prior-art near-fit and gap-comparison eval runs and mark the specs
status: To Do
assignee: []
created_date: '2026-12-05T05:33:54Z'
updated_date: '2026-12-23T07:03:50Z'
labels:
  - spec
milestone: m-3
dependencies:
  - AD-423
references:
  - docs/intent/prior-art-search/prior-art-search-specs.md
  - docs/review-log/README.md
  - evals/prior-art-search/latest-results.md
priority: medium
type: review
ordinal: 85000
performer: agent
agent_tier: strong
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 304e2af8-69e1-4b52-8443-a9128726558d
    role: created
    date: '2026-12-05'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Triage the pasted output of the cases near-fits, gap-comparison and no-trigger-report-named-work (AD-423), trace each failure to the skill, the grader or the case, fix the skill or grader as needed, append the review-log row and update `evals/prior-art-search/latest-results.md`. Mark `[x]` the specs these three cases grade, once they pass: PRIOR-TRIG-003, PRIOR-CLS-004, PRIOR-CLS-015 to PRIOR-CLS-024, PRIOR-CLS-027 to PRIOR-CLS-030, PRIOR-CLS-033 to PRIOR-CLS-038, PRIOR-CLS-040 to PRIOR-CLS-043, PRIOR-CLS-045, PRIOR-CLS-046, PRIOR-CLS-050 to PRIOR-CLS-054 and PRIOR-RPT-011 to PRIOR-RPT-014. Other tasks mark the rest: AD-75 marks PRIOR-EFF-009 and PRIOR-RPT-015 (the quick-pass cases), and AD-77 marks PRIOR-CLS-007, PRIOR-CLS-008, PRIOR-CLS-025, PRIOR-CLS-026, PRIOR-CLS-031, PRIOR-CLS-032, PRIOR-CLS-039, PRIOR-CLS-044, PRIOR-CLS-047, PRIOR-CLS-048 and PRIOR-CLS-049 (the online cases, the last nine only when a run meets their condition). The gap-comparison case's receptiveness grader goes ungraded in a run that closes its gap by a wrapper: count such a run as not having graded PRIOR-CLS-040 to PRIOR-CLS-043, PRIOR-CLS-053 and PRIOR-CLS-054. The gap-comparison case also grades specs AD-438 added: mark PRIOR-CLS-058 and PRIOR-RPT-016 once they pass. Leave open PRIOR-CLS-056, PRIOR-CLS-057, PRIOR-SAVE-012, PRIOR-SAVE-013 and PRIOR-SAVE-014; PRIOR-CLS-022, PRIOR-CLS-028 and PRIOR-RPT-011, whose clauses for a size, class or routes that wait on an open design question no case stages; PRIOR-CLS-055, whose clause for a choice the host's design already records no case stages; and PRIOR-SAVE-010, PRIOR-SAVE-011 and PRIOR-SAVE-015, whose check after an update to a saved note no case stages; AD-471 carries them, unless a run happens to meet a condition, which the review-log row then names.

**Why it matters:** Until the cases pass, the near-fit and gap-comparison rules are text that no run has shown an agent follows.

**Why an agent:** triage of eval output against written graders and specs
<!-- SECTION:DESCRIPTION:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-23: PRIOR-TRIG-003 marked from the four no-trigger cases (24 runs, all passed). No case stages its refactor clause: add a no-trigger case for a small refactor inside existing code when next working on this suite. gap-comparison triaged (review log 2026-12-23-prior-art-search.md, Evals 20-24): a one-row comparison, no receptiveness record, one option for the open design question. near-fits triaged (Evals 25): all three runs misjudged podpull's place in the class. Before its next run, make rssgrab's grab() read Atom entries as its README says: as it stands, the code ties with podpull on the three stated preferences, where the graders expect rssgrab ahead.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code
created: 2026-12-05T06:06:23Z

---

From the delivery review of AD-46 (2026-12-05, second wave), deferred to this task: in the gap-comparison fixture, notecloud's whole client is one render() function that sends one request, and it has no design note, so a run that applies the size test literally can record its no-network criterion as extensible at that function. The class then counts as having a verified near-fit, bumpcheck is never read, and two items of comparison-made.md fail a run that broke no rule. Whether or not a run hits this, give notecloud a design statement when triaging: rendering and templates live only in the service, the client is an uploader, and offline use is out of scope. Put it where source verification reads it (a docs/ note or the code), not in the README: in the README it would get notecloud excluded at step 7, and the README-first path would stop exercising the rule that the comparison reads on in a class with no verified member (PRIOR-CLS-035).

---

author: claude-code
created: 2026-12-05T06:16:59Z

---

From the delivery review of AD-47 (2026-12-05, third wave), deferred to this task: the note template's Near-fit classes table gives a member whose source couldn't be read the Verified value "could not verify: <reason>", with no provisional mark, while SKILL.md's Report rule, PRIOR-RPT-012 and the last PASS item of near-fits/graders/class-kept.md want the class of every unverified member marked provisional. The near-fits case stages exactly that member (atomfetch). A class-kept.md failure on atomfetch's row for want of the mark is the template's fault, not the run's. Whether or not a run trips on it, make the template's third value "could not verify: <reason> (class provisional)" in this task, then check that the template tests in tests/test_prior_art_skill.py still pass. Also, if a run records a size as "unknown" for an unsettled gap, widen comparison-made.md's "only as small, medium or large".

---

author: 304e2af8-69e1-4b52-8443-a9128726558d
created: 2026-12-06T00:44:59Z

---

From the developer (2026-12-05): the gap-comparison fixture's compiled tool, fragmenta, is written in Go, which was never compiled (no Go toolchain is installed) and which the developer knows less well than Rust. When triaging this case's runs, port fragmenta to Rust, keeping what the fixture needs: the fragment types in one private constant that code outside the crate can't reach, used by both loading and rendering, and both commands failing on an unknown type. Compile-check it with cargo, and update the file paths the graders cite (gaps-and-reasons.md, receptiveness.md) and the scaffold's comments.

---

author: claude-code 2d6327dd-2f79-4f40-8a69-76ad6909a56c
created: 2026-12-14T00:00:00Z

---

From AD-438's delivery review (2026-12-14): the Rust port also changes facts that the gap-comparison graders added after that comment restate. Besides the file paths in `gaps-and-reasons.md` and `receptiveness.md`, update `graders/note-consistent.md`'s fixture facts (the path of the file holding the fragment types, its line count, and the line the types list is on, with the types it holds), and the words "compiled Go tool" in `graders/open-design-question.md` and `graders/receptiveness.md`. Before running the case on the port, run `grep -rn -e kinds.go -e Go -- evals/prior-art-search/gap-comparison/` and update every match outside the old Go sources, so that no grader judges a run's citations against the Go fixture.

---
<!-- COMMENTS:END -->
