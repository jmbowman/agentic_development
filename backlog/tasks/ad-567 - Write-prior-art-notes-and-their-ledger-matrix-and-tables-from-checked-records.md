---
id: AD-567
title: Write prior-art notes and their ledger, matrix and tables from checked records
status: To Do
assignee: []
created_date: '2026-12-27T05:33:01Z'
updated_date: '2026-12-27T22:08:47Z'
labels: []
milestone: m-3
dependencies:
  - AD-566
  - AD-66
references:
  - docs/prior-art/2026-12-25-report-and-record-validation.md
  - AD-66
  - AD-62
  - https://github.com/jmbowman/agentic_development/issues/156
  - skills/prior-art-search/references/note-template.md
  - skills/prior-art-search/references/verification.md
priority: medium
type: feature
ordinal: 147000
performer: agent
agent_tier: strong
effort: L
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 581f3e60-1a92-497f-a76b-e9b092bab173
    role: created
    date: '2026-12-27'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The second half of issue #157 item 5. AD-66 moves the reports given in the conversation to checked records, on the tool AD-566 builds; this task does the same for a saved note, if the trial in AD-66 shows that agents use the tool and send what it renders unchanged. The subagents of a full-method run add their evidence, ledger, paper and undone records with the same command and hand back only counts and what they left undone, and the note's matrix, ledger, papers table and near-fit tables are rendered from them. A saved note can be checked later, in CI too, which a report in the conversation cannot. The four record shapes in the comments of AD-66 (addition points, near-fits and gaps, upstream receptiveness, and the seven questions that turn that record into a recommendation) are requirements here, as is the Setup column its 2026-12-21 note describes. AD-90's own note and appendix were rendered from records by throwaway scripts, which is a rough model for the layout.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Subagents add their records with the tool, and the skill and the block of rules pasted into their prompts no longer describe the record formats in prose
- [ ] #2 A note's ledger, matrix, papers table and near-fit tables are rendered from records, and the seven receptiveness questions are computed from the receptiveness record
- [ ] #3 The records a note was rendered from are kept where a check can read them, and CI fails when a note's rendered parts differ from a fresh rendering
- [ ] #4 Before a note is saved, a script checks that every link and commit in it resolves and matches the records, clones or saved `git ls-remote` output, so that none comes from memory (the script AD-62's rule relies on)
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: claude-code 581f3e60-1a92-497f-a76b-e9b092bab173
created: 2026-12-27T22:08:47Z

---

Two traps from the throwaway scripts that rendered the note and appendix of AD-90 (2026-12-25):
- Cutting a claim to a fixed length dropped the caveats, which sat at the end of the record. Two caveats went missing from the papers table of the note that way, and the order of sentences in a record decided what the note said.
- A matrix value became `unverified` with no warning when its evidence was filed under another criterion or another name for the candidate. A renderer should report such a mismatch and not fill the cell.

---
<!-- COMMENTS:END -->
