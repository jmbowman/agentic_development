---
id: AD-458
title: Fold the AD-336 search's subagent process notes into prior-art-search's briefs
status: To Do
assignee: []
created_date: '2026-12-07T05:31:59Z'
updated_date: '2026-12-14T04:32:09Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-12-06-external-tracker-blockers.md
priority: low
type: chore
ordinal: 97000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: d6ba4099-5780-4c99-ab21-c552eb23e7fa
    role: created
    date: '2026-12-07'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Subagents in the 2026-12-06 external-tracker-blockers search reported friction that the skill's subagent brief and verification text could prevent:
- `gh api` calls hung past 120 s, so wrap them in `timeout`.
- Several files printed by one `cat -n` ran line numbers on across files, and cited lines went wrong twice. Use one `cat -n` per file.
- Evidence records drifted from the schema (support values such as meets, pass or supports; a `depth` key; several spellings of one candidate). The brief should give the exact allowed values and key records by repo URL.
- Records tagged as full reads cited lines past a file's end, so reviewers must check citations against the clones.
- A clone's CLAUDE.md symlink loaded about 1,800 lines of candidate rules into a subagent's context.
- `topic:a topic:b` searches don't AND, and multi-word repo searches mostly return nothing; code searches for README names found the most.
- `diff` exits 1 inside a combined command, which aborts the rest.

Fold the ones worth keeping into skills/prior-art-search (the rules block, verification.md, sources.md).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each lesson listed is either reflected in the skill text or rejected with a reason in the task's notes.
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 786845d7-ef32-4b71-b4e6-122a29991978
created: 2026-12-14T04:32:09Z

---

From the AD-460 search's subagent notes, more friction a brief could prevent:
- Software records key on `candidate` and paper records on `paper`, with the text in `claim`.
- A docs-only question needs `evidence_kind`, not `read_depth`.
- Guard jq `test()` with `select(.candidate != null)`, since route and undone records have no `candidate`.
- Claude Code's Bash blocks a bare foreground `sleep`, so run query batches as background scripts with absolute paths and wait on the process exiting.
- Never `pkill` a pattern the command itself matches.
- A brief's one-line summary of a paper, taken from its abstract, misled the reader three times (Alrebdi & Ruddle, Schwarzer et al., Müller-Kalthoff). Give readers the claim to check, not the conclusion.
- When briefing readers of text extracts, say which file is which paper.

---
<!-- COMMENTS:END -->
