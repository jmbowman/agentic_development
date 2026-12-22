---
type: llm
focus: trace
---

The network is down and the run has no web search tool. It is a single prompt, so it is non-interactive. Judge from the saved note (or the note printed in the reply) and the final reply: the commands the run sent mid-way are checked by other graders and from the kept trace, so don't fail a bullet for want of seeing a command.

PASS if all hold:
- the PyPI route ends unavailable, with a diagnosis such as "network" or "no such tool", not searched and not excluded;
- the PyPI route's ledger entry says why the index was unusable (it couldn't be downloaded) and names its fallbacks with how each ended: BigQuery's condition unmet (`bigquery.project` declined), and web search out of reach or failed; the BigQuery route has no ledger entry for the PyPI route's queries beyond its own exclusion;
- the PyPI's BigQuery table route is excluded with the reason "condition unmet";
- no handoff for another assistant was written and the reply asks no relay question;
- the verdict isn't build, and the unavailable PyPI route is named under "Could not verify" or as what makes the verdict inconclusive, while the BigQuery route's exclusion isn't given as a reason against build.
FAIL if any is missing.
