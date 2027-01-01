---
id: AD-526
title: Fold AD-517's brief and triage lessons into the delivery-loop references
status: To Do
assignee: []
created_date: '2026-12-18T14:26:02Z'
updated_date: '2027-01-01T19:14:20Z'
labels: []
milestone: m-6
dependencies: []
references:
  - AD-486
  - AD-517
priority: low
type: docs
ordinal: 132000
performer: agent
agent_tier: moderate
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5a6c76fb-67d9-4bbc-9d4c-356cb4b22148
    role: created
    date: '2026-12-18'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AD-517's review loops (session wrap-up, 2026-12-17 to 18: intent waves 1-4, delivery waves 1-7) turned up brief and triage lessons for skills/delivery-loop/references/briefs.md and references/review-loop.md. AD-486, where such lessons collected, is Done.
- After a change to a specs file's Terms, list every [x] spec that uses a redefined term and check it against the code or skill text: widening "the instruction files" to include .claude/rules/ left WRAP-RULE-001 false through three waves.
- Search for a changed rule by its verbs (approv|confirm|choose|writes nothing) and by the task IDs that carried it, not only by its phrases: phrase searches missed "writes nothing unconfirmed" in docs/decisions/checkpoint-cadence.md and AD-131 ("issue capture").
- For a skill that runs shell commands, have reviewers also run them from a subfolder of the repo: two delivery waves found git commands that answered wrongly there (rev-parse's output form, relative paths given to check-ignore and ls-files).
- Recursive greps need -R to follow the .claude/rules/ link, and should exclude .pytest_cache and .venv as well as __pycache__.
- Don't cite gitignored tmp/ decision-log rows in tracked task text, which outlives the worktree; cite the LLD's Decisions row or another tracked record.
- On the open question of one-phrase fixes (how triage applies "worth another wave on its own" when a wave runs anyway): AD-517's triage let a correct one-phrase fix ride with a batch that had a finding accepted on its own merits, only in a file the change already edits, and rejected one in a file the change didn't touch (intent wave 3, W3-3).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 references/briefs.md and references/review-loop.md carry each lesson, or the task records why one is left out
- [ ] #2 The delivery-loop LLD and specs reflect any change of rule
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: be962358-98f4-47c1-bd41-299ec9b6501c
created: 2026-12-19T01:31:15Z

---

From the AD-99 review loop: a brief that asks for a whole-repo recursive grep should exclude `.venv/`, `__pycache__/` and `_vendor/`, or suggest `git grep`, which skips ignored files. Otherwise the hits include beartype's files under `.venv/`, compiled `.pyc` files and the gitignored `commit-message.md` (briefs.md's grep bullet excludes `__pycache__` only for greps over a skills folder).

---

author: claude-code e2e1731d-b15d-4175-95c9-431107d67c7b
created: 2026-12-21T04:14:29Z

---

Brief lessons from AD-119 (session-wrap-up slice 4), drawn from its subagents' process notes on 2026-12-20, to fold into references/briefs.md with the rest:
- Read limit: a large doc needs two or three Read calls, or `allow_large`; say so up front, and say that an LLD's Decisions table sits in the last page. Five readers lost a call to this.
- Wave numbers: state the loop-wave to folder mapping at the top of the brief (wave 1 is folder wave-12), since folder numbers run on across slices.
- "Only when" specs: warn reviewers that "shall … only when" limits an action and doesn't require it; a reviewer read one as a mandate and reported a missing precedence.
- Changed terms: list the defined terms a change edits and ask which `[x]` specs read them; "changed specs still marked [x]" misses a term that changes unchanged specs.
- Memory index: a blind reader loads the developer's memory index as well as the repo's instructions; tell it to use invented examples, so real entries don't reach a report.
- Index state: check `git status` before briefing. `git diff HEAD` hides a staged change the working tree has undone, and unmerged files with no markers alarm reviewers unless the brief says so.
- Shared checks: give each check that every lens could make (the README, `[x]` specs, which tasks cite the specs) to one named reviewer, or nobody makes it.
- Earlier rulings: quote a ruling in the brief instead of summarising it (a summary brought back the wording that caused a finding), and point reviewers to the rulings in the probe reports, which quote the passage each finding was about.
- Dependent tasks: tasks that depend on a change can cite manual-script sections by name, not spec IDs; have the reviewer grep the manual script too.

---

author: claude-code df49d0d2-8fbf-44bb-a91e-55f0ab7e26a8
created: 2026-12-21T21:16:33Z

---

Brief and triage lessons from AD-119's delivery loop (session-wrap-up slice 4): (1) grep for every restatement of a fix by meaning, in several phrasings, not only its exact words: wave 1 grepped "one write" and missed the same claim worded "one place", which wave 2 then found; (2) a triage brief quotes the wave-limit rule: one triage claimed the loop escalates after its fifth wave; (3) a brief that has a subagent run scaffolds in scratch gives the removal form "${dir:?}", since Claude Code blocks rm -rf on an unguarded variable path; (4) a brief that calls graders "standard copies" names the reference case, since the suite has two variants of no-shell-write.md; (5) a brief names each wave's folder beside its loop number (wave 5 is folder wave-19).

---

author: f8dec9d1-1ced-4bb4-b878-89f8e6fad99d
created: 2026-12-22T04:12:50Z

---

From AD-99's delivery loop (subagent notes of waves 24, 26, 27 and 28), two harness facts for references/briefs.md: (1) wave snapshots are folder trees holding only the changed files: find the batch with `diff -rq <old> <new>`, leaving out the review, triage, fixes and batch files, and name any file new in this wave, since `git diff --no-index` on a path missing from the older snapshot fails with "Could not access"; (2) restatement greps hit stale copies: exclude `evals/*/results/` (which holds old copies of skill text), `__pycache__`, `.ruff_cache` and `.pytest_cache`.

---

author: claude-code 78b68029-f30e-4205-8371-668704c9f16f
created: 2026-12-23T15:16:37Z

---

Brief lessons from the reviewers of AD-119's waves 21 to 29 (2026-12-21 to 22), from their process notes:
- Output size: print one long file per Bash call, capped at about 29,000 bytes (`head -c 29000`). Over about 30 KB, only a 2 KB preview comes back, and many readers hit this even when the brief warned them.
- Eval verdicts: say where the per-grader verdicts are (`evals/<skill>/results/<UTC time>/aggregate-result.json`), and how a kept trace maps to its case and run (the `kept temp:` line just before each `run n/m` line in the runner's output).
- Shared graders: list the graders that are identical across cases (compare checksums), so each is read once.
- Decisions rows: quote the row's first cell, since the rows have no numbers.

---

author: 2cc364ba-e943-4ff2-8b06-57788966c965
created: 2026-12-23T18:05:35Z

---

From a review wave on 2026-12-23: `briefs.md` suggests `command grep`, but `xargs command grep` fails because `command` is a shell builtin. After `xargs`, use plain `grep`, which is GNU grep there.

---

author: 1d8d2a34-b725-484d-8130-ff5f883ed650
created: 2026-12-24T01:38:49Z

---

From the human-review prior-art loop (2026-12-19 to 21, 13 waves; docs/review-log/2026-12-19-prior-art-human-review.md and 2026-12-21-prior-art-human-review.md), more lessons for briefs.md, review-loop.md and review-log.md:
- Triage files mark a verified finding 'wrong: yes' (the artifact was wrong), while the review log's Wrong column counts findings that failed verification; two reviewers nearly reported a false miscount. Give triage a word of its own, such as 'verified'.
- review-log.md doesn't say how to count a fix that adds a note to a task the change doesn't otherwise edit: one triage ruled such a note Accepted (wave 12, AD-166), another Deferred (wave 13, AD-529.2).
- Wave snapshots are nested folders (backlog/tasks, docs/...), so a brief's 'file by file' with a top-level glob compared nothing; say to compare per subfolder, and to word-diff a long one-paragraph-per-line doc on its own, since longer outputs were cut off mid-diff.
- When a batch adds subtasks, the brief should ask reviewers to check the parent task against any new ruling: the parent still offered a measure the developer had ruled out.

---

author: 1d8d2a34-b725-484d-8130-ff5f883ed650
created: 2026-12-24T01:52:17Z

---

Scratch naming, from the same session's wrap-up: its prior-art run directory was tmp/prior-art-search/run-1/, with derived extracts (per-searcher text dumps, extracted papers) loose beside it in tmp/prior-art-search/, while the main checkout's convention is tmp/prior-art-search/<task-id>/. With review records under tmp/review-waves/<component>/ as well, the session's scratch was scattered across unrelated-looking paths, which made sorting it at wrap-up hard. The briefs and run-directory guidance should name a prior-art run directory tmp/prior-art-search/<task-id>/ and keep derived extracts inside it (the prior-art-search skill's harvester.md names the run directory, so the change may also touch that skill).

---

author: ba139fd8-fb05-4344-8583-4bee78c1f268
created: 2026-12-25T01:00:53Z

---

Three agents each wrote a script to check that every 'Old' text in `triage.md` occurs exactly once in its file, or that every 'New' text was applied. Consider shipping one. A brief for a note's review should also say where each paper's text or abstract is, including papers read for an earlier note.

---

author: claude-code 5d9e0a83-28f1-4b14-8c64-73f40c02fd09
created: 2026-12-25T05:07:28Z

---

Brief lessons from the AD-533 review waves (2026-12-24), from the reviewers' process notes:
- Changed specs: when a change splits or adds a spec, tell reviewers to search for every spec that cites the changed ID, and for the list of rules a subagent's prompt must carry. PRIOR-SRC-010 was missed by the brief and by its suggested searches.
- Graders: point grader reviewers at `evals/README.md`, the only place that gives the `focus` default and the sandbox's hosts. Case tags are in `prompt.md`, not `case.yaml`.
- Triage: point triage at `references/review-log.md` for what "found" and "wrong" count.

---

author: claude-code 7c0f265b-ac7e-4ca9-8361-438d90cc7643
created: 2026-12-25T08:00:45Z

---

Four lessons from the review loop of AD-223 (2026-12-25), partly from its subagents' process notes:
- Name the tool's docs: when a note says how a tool behaves, its review brief lists that tool's live docs as sources, even if the change is only about papers. The loop's worst error, that an `Edit` deny rule doesn't stop `sed`, couldn't be checked against any source the brief named.
- Read untouched sections whole: one stale sentence called the papers only "one serious paper", so searches for their names and IDs missed it.
- Add no files during a review: the brief said there were no untracked files, and then the wave's review-log row appeared. Write it once the wave has reported.
- State the no-findings case: `review-loop.md` tells every wave to dispatch triage, but the review log shows that waves with no findings end the loop without it.

---

author: claude-code 581f3e60-1a92-497f-a76b-e9b092bab173
created: 2026-12-27T22:08:46Z

---

From the review loops of AD-90 (2026-12-25 to 27), lessons for references/briefs.md:
- Notes that cite papers: tell reviewers where the full texts are, and have them compare each cited claim with the paper, not with the records of the run. Comparing with the records passes a claim that leaves out an arm of the experiment.
- Affected tasks: search for the files a change removes and for what it does, not only for task IDs. AD-62 and AD-398 were affected and cite none of the changed tasks.
- Task order: when a change sets the order of tasks, have a reviewer copy backlog/ to scratch, set the first task to Done there and run `next`. `why` does not show that the queue would rank a later task above an earlier one.
- Scope: say outright to look only inside the repo and the folders named. A reviewer ran `find /` for a file the brief had already covered.

---

author: claude-code 619befc2-5358-407d-90e6-101eef663a4d
created: 2026-12-27T23:45:39Z

---

From AD-544 (wave 44 triage): the triage bar in review-loop.md pulls two ways on a true contradiction that changes nothing a reader does. It accepts a finding only when it is worth another wave on its own, but accepts a gap when two passages contradict. That triage took the first as the overriding test and deferred the finding. Say which wins.

---

author: claude-code ac64b383-1890-476b-ac16-8ce8f64bea31
created: 2027-01-01T19:14:20Z

---

Lessons from the review loops of AD-477 (2027-01-01, intent waves 1 to 4 and code waves 1 and 2), partly from the subagents' process notes:
- Probe rulings: check a ruling that says "fixed in X and Y" in each file it names. One named a Decisions row and a spec, and only the row had the fix; the next wave found it.
- Decision log: check log text that triage proposes against the specs it sits beside. One proposed reason contradicted PRIOR-SRCH-010 and came back as a fork in the next wave.
- Structure tests of skill text: have the reviewer change one clause at a time in a scratch copy and run the tests. Ten changes that broke a spec passed every test, some because a pattern searched a whole section and matched another command.
- Bundled findings: say how to rule on a finding that holds several gaps of different weight. One held ten; triage accepted two and rejected eight under one ID, which the review log can count only as one accepted finding.
- The slice's own task edits: "deferred" means work done after the change, yet closing the slice's tasks and correcting their criteria is due by hand-back. Say which ruling that gets.
- Triage briefs: list the probe runs already done, and ask whether the accepted batch calls for new ones.
- Request budgets: give one for every service the change touches. A budget that named two services left the others untested until the next wave.
- Removed names: when checking that a name is gone, also search for its regex-escaped form. A grader's pattern held libraries\.io with a backslash, which the usual search for libraries.io does not match.

---
<!-- COMMENTS:END -->
