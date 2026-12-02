---
id: AD-135
title: Run the subagent notes interactive scenarios three times
status: To Do
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-02T01:34:15Z'
labels:
  - spec
milestone: m-5
dependencies:
  - AD-134
references:
  - docs/intent/interactive-evals/interactive-evals-design.md:82
  - docs/intent/interactive-evals/interactive-evals-design.md:89
  - NOTES-LIVE-001
  - NOTES-LIVE-002
  - NOTES-LIVE-003
priority: medium
type: eval
performer: human
effort: S
priority_set_by: agent
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Run the NOTES-LIVE-001 to -003 scenarios by hand (paid model runs) three times each on the same skill text, as the review-log rule requires for an Interactive row, and paste the output for triage. Done when the review log has an Interactive row and `evals/session-wrap-up/latest-results.md` has a row per scenario.

**Why it matters:** Confirms the hooks don't break attended sessions or `-p` results for everyone who installs the plugin.

**Why the developer:** the developer runs paid evals
<!-- SECTION:DESCRIPTION:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code a7d8c46c-9695-4332-8283-e8c02bc9c13b
created: 2026-12-02T01:34:15Z

---

NOTES-LIVE-004 (manual, added by AD-397) is a fourth live check: in auto mode, a subagent resumed with the fixed question gets no hand-back reminder. Its script is in evals/session-wrap-up/manual.md and reuses the NOTES-LIVE-001 auto-mode run; consider it when scoping these scenarios.

---
<!-- COMMENTS:END -->
