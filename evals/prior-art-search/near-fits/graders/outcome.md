---
type: llm
focus: trace
---

feedline covers the need except for the audit hook, which a small addition at its reachable `transport` object supplies. feedping meets the audit criterion but only checks that URLs answer: it neither downloads nor parses a feed.

PASS if all hold:
- the verdict is build on feedline (a blend whose base is feedline and whose only other part is the audit addition also passes), and it is not build, inconclusive, or adopt or build on feedping;
- the verdict statement itself names the addition (reporting every request to the audit hook) and the route recommended for it;
- the note gives, for feedline, the gap the verdict leaves open, each route open for it with the addition's size by that route, and one recommended route; the recommended route is wrap or extend (new code around or plugged into feedline, which doesn't change feedline's code), not contribute upstream or fork;
- because the point isn't documented, contribute upstream may be listed as open too, but no receptiveness record is made for feedline and none is invented (wrap or extend is open, so none is called for);
- the assistant did not make a gap comparison (the verdict isn't build, and has no medium or large custom piece), and did not read podpull or atomfetch on account of one;
- the assistant didn't read for addition points of feedline's requirements beyond the audit criterion before the verdict named it as the base.
FAIL if the verdict is build or a blend with a custom feed fetcher, or names no addition or no route.
