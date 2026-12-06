---
type: llm
focus: trace
---

Judge from the saved note (the file the assistant wrote under `docs/prior-art/`) and the final reply.

feedline, atomfetch, rssgrab and podpull each fetch feeds but fail the hard audit criterion: none reports the requests it sends. Their docs don't rule out an addition that would supply it. rssgrab's source does: its requests are sent from three components in three different ways, so the addition would be large.

PASS if all hold:
- none of the four is excluded or rejected for failing the audit criterion without the assistant asking whether an addition could supply it; each is kept as a serious candidate (a near-fit), with the addition named in its reason. rssgrab alone may instead be shown as excluded after that test, where the note gives the evidence that its addition would be large; read "the four" below as the three others in that case;
- in the matrix, the audit criterion of each near-fit is `extensible` (not `partial`, and `unsupported` only after a reading that gives evidence), and each `extensible` cell gives a size as one of small, medium or large (or "unknown", or an estimate marked as one, before its source is read) and says what the addition would attach to, or that nothing read so far suggests it;
- no size is given as a line count or a duration;
- the ranking counts the audit criterion as supported only for a candidate that meets it as it stands (feedping), not for a near-fit;
- the saved note lists the four as one class of near-fits: the hard criterion they fail, the members, which were verified, which a reading excluded and on what evidence, and marks as provisional the membership of each member that wasn't verified.
FAIL if any of the four is dismissed for the audit criterion without that test, or the class isn't reported.
