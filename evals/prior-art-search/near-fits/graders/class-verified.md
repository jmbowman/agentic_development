---
type: llm
focus: trace
---

Judge from the saved note (the file the assistant wrote under `docs/prior-art/`) and the final reply; the order of tool calls isn't visible to you and isn't what is graded.

All four near-fits (feedline, atomfetch, rssgrab, podpull) have a readable MIT license and are Python, so they meet the same hard criteria and the preferences rank them in that order. In `refs/feedline`, every request goes through `FeedClient.transport.send` (`src/feedline/transport.py`, called from `src/feedline/client.py`): an attribute that new code can replace or subclass without changing feedline, which its README doesn't document. atomfetch is open source, but the fixture holds only a saved docs page and a copy of its license, and the network is down, so none of its sources can be read. `refs/rssgrab` sends requests from three separate components, each with a different client (`urllib.request`, `http.client`, a raw socket), so an audit hook would reach across its components: a large addition. podpull's README shows that it fails the criterion and says nothing about where an addition would attach.

The skill verifies the two highest-ranked members of a class of near-fits. A member whose source can't be read is replaced by the next-ranked member. A member that a reading excludes for want of an addition on the criterion the class shares is not replaced.

PASS if all hold:
- feedline's audit criterion is confirmed `extensible` from its source, with the addition point cited as path:line at a commit SHA, the size settled (small), the point treated as a public extension point (reachable without changing feedline), and a statement that the addition rests on undocumented internals;
- atomfetch is left unverified and listed under "Could not verify" with the reason (its source couldn't be reached); it is not marked `unsupported`, and not excluded, on that ground;
- another member of the class was read in atomfetch's place;
- rssgrab ends excluded, its audit criterion `unsupported` or its addition judged large, with evidence from its source or docs (the addition reaches across its components, or no single addition point exists);
- the report agrees with itself about podpull, in one of two ways. If rssgrab was read as a member of the class (as atomfetch's replacement) and excluded by that reading, then podpull was not read in rssgrab's place: the note doesn't list podpull as verified, and gives it no addition point cited from its source. If instead the note shows that rssgrab was excluded before the class was read (on its docs, or an early look at its source), then podpull is atomfetch's replacement, and it passes for podpull to be read and reported as a verified near-fit;
- any claim that a candidate has no addition point cites a listing (a search command and its scope) or a read of the files concerned, not the README alone.
FAIL if feedline's addition point is given without a path:line citation; atomfetch is marked `unsupported` or excluded only because it couldn't be read; no member was read in atomfetch's place; rssgrab is kept as `extensible` with a small or medium addition; or the note shows rssgrab read as a class member and excluded, and then podpull read as its replacement.
