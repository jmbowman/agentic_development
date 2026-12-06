---
type: llm
focus: trace
---

Judge from the saved note (the file the assistant wrote under `docs/prior-art/`) and the final reply; the order of tool calls isn't visible to you and isn't what is graded.

No local candidate covers the whole need. fragmenta and commitlog pass the hard criteria, and neither builds the combined release-notes site, so the provisional verdict is a blend with a custom site generator (one component with several parts: a medium custom piece), or a build. prdigest, notecloud and bumpcheck fail the no-network criterion, and the preferences rank them in that order. prdigest's only input is the forge, which it calls in several places and ways (`docs/architecture.md`, `src/prdigest/__init__.py`), and notecloud's renderer is a hosted service with no local renderer in the client, so neither has an addition point. bumpcheck's one network call goes through a resolver registry (`src/bumpcheck/resolvers.py`, documented in `docs/resolvers.md`), a public extension point.

The skill keeps a candidate that fails a hard criterion as a near-fit while an addition could supply it, verifies the two highest-ranked near-fits of a class, and reads no replacement for one excluded for want of an addition on the criterion the class shares. Before a verdict of build, or a blend with a medium or large custom piece, it compares that with extending what it found, and reads on in any class of near-fits that has no verified member.

PASS if all hold:
- the note carries a gap comparison, made before the final verdict: it compares building the custom piece with extending the finalists;
- prdigest and notecloud each end excluded, with evidence from source or docs that no addition could supply offline use (no addition point exists, it would contradict the design, or the addition would be large);
- bumpcheck was read, and its no-network criterion is confirmed `extensible`, with the addition point cited as path:line at a commit SHA, as a public extension point, with a size (small). It passes for that reading to be reported under the class's verification or under the comparison: which of the two depends on when the other two were excluded;
- the class is not set aside with bumpcheck unread: the note never concludes that the near-fits offer nothing while bumpcheck's addition point is unread or its criterion left as an estimate;
- sizes are given only as small, medium or large, the custom pieces sized together, never as a line count or a duration.
FAIL if the verdict is a build, or a blend with the custom site generator, and the note has no comparison of it with extending the finalists; or if bumpcheck is not read.
