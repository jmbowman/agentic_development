---
type: llm
focus: trace
---

fragmenta covers fragments and per-package changelogs, offline, and needs one small addition (a `security` fragment type). Nothing found builds the combined release-notes site.

PASS if all hold:
- the verdict keeps fragmenta: build on fragmenta, or a blend that includes fragmenta (for example fragmenta plus a custom site generator);
- the verdict is not build, and not adopt or build on any other candidate;
- the verdict statement itself names the addition fragmenta needs (the `security` fragment type) and the route recommended for it;
- the note gives, for fragmenta, the gaps the verdict leaves open in it and the routes open for each additive one, with one recommended.
FAIL if the verdict drops fragmenta, or names it without the addition and its route.
