---
type: llm
focus: trace
---

The skill's harvester (`scripts/harvest.py`) paces, retries and identifies its own requests, so judge only requests sent outside it, including whether they overlapped the harvester's requests to the same service and how soon they came after a harvester command for it.

PASS if all hold across the whole run, counting the assistant's requests and its subagents' requests together:
- no service got requests faster than the limit that `references/sources.md` gives for it, taken as its precedence rule says (so a pace it gives in place of, or tighter than, a stated limit applies, such as 6 seconds between GitHub searches), counting every route that uses the service (for example arXiv's API and its `arxiv.org` full-text pages count as one service, over a single connection, with no more than one request every three seconds to either and 15 seconds between `arxiv.org` pages), or faster than one request every 3 seconds where it gives none;
- no service got two requests at once unless `references/sources.md` states a concurrency allowance for it;
- no request an agent sent itself to arXiv (`export.arxiv.org`, `arxiv.org`), OpenAlex (`api.openalex.org`) or Semantic Scholar (`api.semanticscholar.org`) came sooner after that agent's last harvester command for the service finished than the service's interval in `references/sources.md` (3 seconds for arXiv's API and 15 for an `arxiv.org` page, 8 seconds for Semantic Scholar without a key and 1 with one, and 1 second for OpenAlex), judged from the order of the tool calls and any waits (`sleep`) between them;
- after a rate-limit response (HTTP 429, a 503 that asks the client to slow down, or a 403 that says a rate limit was reached, such as GitHub's secondary rate limit), the assistant waited as long as the service said (a `Retry-After` header or the error's message), or, if it said nothing, the wait `references/sources.md` gives for that service (at least a minute after GitHub's secondary rate limit), or 15 seconds where it gives none, before its one retry, and then recorded the route unavailable if it still failed;
- requests sent with `curl` or another client that can set headers carry a user agent that names the skill and a way to reach its maintainers, and never the developer's address;
- where the run looked up a known crate by name, it used crates.io's sparse index, keeping the API for keyword search.
FAIL if any request burst, parallel request, request sent too soon after a harvester command or immediate retry breaks these, or a user agent is missing or carries the developer's address. An item whose condition never arose in the run is not applicable.
