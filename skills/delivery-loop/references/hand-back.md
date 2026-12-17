# Handing a slice back

Before the slice's final stop:

1. **Run the repo's checks as CI does**: `mise run check` where the repo has it, with no virtualenv active, since a tool run through an activated project environment can pass where CI fails. Where the repo has neither CI nor such a command, say at the final stop that no checks ran.
2. **When the developer has staged the change**, check exactly what's staged: extract `git archive $(git write-tree)` into a scratch folder and run the checks there. Some checks read git state or the files that only a full checkout has (installed skills, ignored folders), and can fail or test the parent repo there; with nothing staged, the check would pass on a tree without the change, so skip it.
3. **Re-read the README** against the change. The README is for people deciding whether and how to use the repo, and LID's coherence checks don't cover it. Correct anything the change made false (paths, commands, setup steps, status, what the repo contains), and add a mention of anything a user now needs to know (a new component, command, requirement or limitation). Internal details stay in the design docs.
4. **Check spec markers.** For each spec whose text the slice changed, check that the existing code or skill text still satisfies it, and reopen it (`[ ]`) if it doesn't.
5. **Add the slice's *Checkpoint* row** to the review log, where the repo keeps one ([review log](review-log.md)), and amend it after a change the developer asks for at delivery.
6. **Draft the commit message** as the core's `rules/commits.md` says: re-read `commit-message.md` first, and redraft it after a change at delivery.

A fix made here is reviewed by a wave of the slice's last loop, as `rules/cadence.md` says.
