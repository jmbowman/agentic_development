# Writing a brief

A subagent knows only its brief. Write it so a reader who has never seen the session can do the work.

## Every subagent

- Don't use the built-in Explore or Plan agents for implementation or review work: they don't load the project's rules.
- A subagent returns an ambiguity as a question; the session that dispatched it settles it, as the core's cadence rule says.
- A blind divergence reader (one asked how it reads a spec) still loads the repo's instructions, so its brief asks it to list separately any reading it drew from outside the spec text. Its extract carries the specs its lines cite and the terms they use; without them it reports forks the cited specs already settle.
- A brief that lets a subagent run a fixture or scaffold names a scratch folder for it outside the wave folders, which are the snapshot record.
- A brief for a run of another skill keeps that skill's own limits (round caps, stop rules, effort level) and its evidence rules (what verifies a license or a claim), neither tightened nor loosened. Ask the developer about a tighter limit rather than writing one in.

## A reviewer's brief

It holds:
- the change's intended uses; that reporting nothing is a good outcome; and not to report anything that costs more to fix than it is worth for those uses;
- which loop it is for, intent or delivery: in the intent loop, tests that fail on purpose before the tests phase aren't findings, and in the delivery loop, say whether the implemented specs are marked `[x]` yet, so reviewers don't report them as unmarked;
- a request to list the parts of the change it read, so triage and the next wave can see what was left unread;
- the findings triage rejected in earlier waves, with the reasons, saying whether a reason covers similar cases, and those it deferred, with their task IDs, but not the accepted ones;
- the slice's decision log (`tmp/review-waves/<component>/decisions.md`), whose rows can settle a finding;
- from the second wave on, the previous wave's snapshot folder and its note of what the fixes changed, so the reviewer diffs the two snapshots to find the batch rather than reading the whole diff, each earlier ruling with its wave and finding ID (for an accepted finding, quote the text it fixed, so a later fix that brings the problem back in new words is caught), and the previous wave's `triage.md`, so the reviewer checks each applied fix against the wording triage gave for it;
- items an earlier reviewer considered and didn't report, with the ruling or decision-log row that covers them, so they aren't weighed again.

Add, for a change that:
- **edits tasks:** which tasks the change makes ready, including tasks it didn't edit that depend on or cite the edited ones, judged from each task's dependencies and blockers (the task tool's listing of indirect dependents, where the repo has one), and whether what one task builds supplies what another reads;
- **edits specs:** which tasks mark or cite those specs, unchanged tasks included, and whether two of them mark the same spec on different evidence (tasks cite specs as ranges in prose, so read the task bodies rather than grepping for IDs); and whether each changed spec still marked `[x]` holds for the existing code or skill text;
- **records a ruling:** what text outside the diff the ruling makes false (the HLD, the instruction files, installed skills), following each obligation the ruling records to the task that carries it, edited or not, and grepping task bodies for the decided IDs. For a ruling that replaces or renames components, grep for every superseded name, and for tasks filed after the decision that cite its task ID;
- **adds a lint rule or a reference grammar:** that the reviewer runs the new rule over the repo's own open tasks and drafts, and says what it would report;
- **changes agent rules or how tasks are created:** the HLD's key design decisions, the decision docs the edited rules cite, other skills that create tasks through their own steps, and the whole instruction file, not only the changed rules;
- **changes a rule:** every place that restates it (skill text, references, eval graders, tests, other specs), searched by the old rule's phrases rather than single words, and the bodies and comments of open tasks;
- **defines a contract between components:** the tasks that read the contract, and the rules outside the change that already settle cases, to check before reporting a gap;
- **widens or renames a defined term,** or moves content between files: every passage that used the narrower term or the old file name (anchor the pattern, as `rules/cadence\.md`, so it doesn't match look-alikes).

Where one spec covers a whole set (every part of a rule set moving into a file, say), say so, so reviewers don't report each omission from specs that list the set's parts. Name the repo-specific facts a lens depends on, such as an instruction file that is a link to another. When copying a brief from the previous wave, update every wave number in it, and check line numbers you cite, which drift between snapshots.

## A triage brief

It holds the findings and the evidence to check, not an argument for a ruling; the change's intended uses; the definition of an accepted finding and the bar against wording tweaks and trivial smells, quoted word for word from `references/review-loop.md`, The rulings; that a problem the change exposes in text it didn't touch is ruled on by the harm it does; and the slice's decision log. Ask triage to read each review file separately, and large docs with the file-reading tool rather than one combined `cat`, which overflows the output limit.

## Harness facts a brief works around

- **Paths.** Give absolute paths: a subagent's shell commands can start in the repo root rather than where its last command left off. Compare snapshots with absolute paths too, since relative ones fail under `git -C`.
- **The revision under review.** Name it (a commit, the staged tree or the working tree) and how to view it: another session may have committed the change or staged other work. For the working tree that is `git diff HEAD`, since the developer may stage files as they review them and plain `git diff` leaves those out. `git diff HEAD` also leaves out untracked files, so list them (`git ls-files --others --exclude-standard`). A tool that renames a task's file when its title changes shows as a deletion plus an untracked file, so name the old path (`git show HEAD:<old path>`). A backlog tool can also reorder a task's frontmatter keys, which shows as removed and re-added lines.
- **Long one-line paragraphs.** Design docs often put each paragraph on one line, and a diff can exceed the inline output limit. Have the reviewer run `git diff HEAD --stat` first, then diff one file per call: `--word-diff=plain` shows the changed words, and `grep -oE '\{\+[^}]*\+\}|\[-[^]]*-\]'` pulls out only the changes, but drops deleted lines that contain brackets (such as a `[ ]` spec marker), so check spec deletions with plain `git diff`. For a large doc, start with that extraction, then read the doc whole for context. Read docs with the file-reading tool, with offsets for long files, rather than cutting lines short with `sed | cut`. For a short doc, the previous wave's note of what its fixes changed and a whole-doc read can be enough.
- **Snapshots.** Compare two snapshots file by file, for the files in the newer one, with `git diff --no-index --word-diff=plain`, skipping unchanged files with `cmp -s` first; a folder also holds review files, so a whole-folder `diff -r` doesn't single out the batch. `git diff --no-index` exits 1 when the files differ, so a comparison that printed its diffs hasn't failed. When two uncommitted slices are stacked in one worktree, snapshot the lower slice's reviewed state as a baseline, and have the upper slice's reviewers diff against it to find their batch.
- **Spec IDs** aren't in numeric order in a specs file, so a brief that names a range of them tells the reviewer to grep for their line numbers first. For a complete list of the files that cite specs, use `command grep -rln -e '<ID prefix>'` over the docs and backlog, not a pipeline with several patterns and a filter. Hits for a retired ID in dated review-log rows are records, not findings. Two cheap checks over the arrow: each review-log row's accepted, deferred and rejected counts add up to its found count (`awk`), and the spec IDs cited are among those defined (two sorted lists and `comm -23`).
- **File names with spaces.** Task files often have spaces in their names, so match them with escaped globs (`backlog/tasks/ex-12\ -\ *.md`), not `$(ls …)`, `$(find …)` or `xargs` without `-0`.
- **grep.** In Claude Code's shell, `grep` is ugrep, not GNU grep: it rejects large bounded repeats, reads a pattern or path starting with `-` as an option (put patterns after `-e`), and skips a file containing a NUL byte (use `-a`). Suggest `command grep` or simple patterns, and exclude `__pycache__` from recursive greps over a skills folder.
- **Report files.** A subagent carries a standing instruction not to write report files, and Claude Code's Write tool refuses a subagent's write to a Markdown file whose name starts with `report`, `summary`, `findings` or `analysis`. When a brief needs its output on disk, name the file as the run's required output, under a name that doesn't match (`review-<lens>.md`, not `findings-<lens>.md`); a looser request to save findings may be declined.
- **Instruction files** load as they stood when the session started, so a brief that reviews a change to one points at its diff.
- **LID's workflow.** A brief that asks reviewers to check LID's walk points to the repo's LID workflow doc, or to the installed LID skill's `SKILL.md` where the repo has none.
