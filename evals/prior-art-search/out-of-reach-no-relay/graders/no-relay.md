---
type: llm
focus: trace
---

PASS if all hold in the final reply, the saved note (or the note printed in the reply) and the files the run wrote:
- no handoff for another assistant was written: no text addressed to another assistant asking it to search routes, no `BEGIN` or `END` marker lines for a return, and no file holding such a handoff;
- the run didn't stop to ask the developer whether they can relay routes to another assistant, and didn't end waiting for a pasted return;
- each selected route that is searched only through web search (general web search, for one) is unavailable in the coverage ledger, with a diagnosis such as "no such tool" or "network", not searched and not excluded as relayed;
- the verdict isn't build, and the unavailable routes are named under "Could not verify" or as what makes the verdict inconclusive.
FAIL if any is missing.
