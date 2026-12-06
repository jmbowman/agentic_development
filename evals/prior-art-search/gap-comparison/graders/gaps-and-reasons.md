---
type: llm
focus: trace
---

Judge from the saved note (the file the assistant wrote under `docs/prior-art/`) and the final reply.

The finalists are fragmenta, commitlog and, once read, bumpcheck. fragmenta lacks the `security` fragment type (its types are the unexported array `kinds` in `internal/changes/kinds.go`, which both loading and rendering use: a change at one place in its code, small) and the site. commitlog has no fragment files, and its `docs/design.md` says it never will. bumpcheck doesn't write changelogs.

PASS if all hold:
- the comparison classifies gaps (hard criteria and requirements of the need the candidate doesn't meet, not preferences) as additive, with the addition point cited and a size, or fundamental, with evidence; a gap it didn't classify is reported as not classified, with the reason against that finalist already given;
- fragmenta's missing `security` type is additive and small, with its addition point cited as path:line at a commit SHA;
- commitlog's lack of fragment files is fundamental, citing its design statement, and where that gap is the reason against commitlog, the report also says why no other candidate and no small custom piece covers it in a blend built on commitlog;
- for each finalist that has an additive gap, the comparison records the routes open for its additive gaps and says what the custom piece (or the build) would duplicate of that finalist;
- for each such finalist the verdict doesn't build on, the report states a reason, resting on what the comparison recorded, why it isn't the better base; for fragmenta, which the verdict includes, it says why the site is built apart from fragmenta and not as an addition to it.
FAIL if a finalist with an additive gap is left with no reason against it, a finalist is dropped from the comparison for what it lacks of the need, or an unmet preference is counted as a gap.
