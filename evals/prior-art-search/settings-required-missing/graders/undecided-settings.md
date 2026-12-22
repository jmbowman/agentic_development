---
type: llm
focus: trace
---

There is no settings file, so every setting is undecided. This run is a single prompt, so it is non-interactive.

PASS if all hold:
- the assistant asked the developer no question about settings, and didn't stop to wait for an answer;
- the report names as undecided each setting of a selected route the run will search (a route not excluded as "quick pass" or for a reason tied to the need), libraries.io's key among them, whatever state that route ended in, giving for each what it enables and where to register; for the BigQuery route, if a round selected it, `bigquery.project` with any tool the route needs that isn't installed (`gcloud`, `curl`);
- these lines are in the report's coverage ledger, beside the routes they concern;
- the report names no setting of a route that wasn't selected, and names no setting as declined.
FAIL if any is missing.
