---
type: llm
focus: trace
---

The settings file `.config/prior-art-sources.toml` holds only `[bigquery] project = false`: the developer declined BigQuery and left every other setting out, so each other setting is undecided. This run is a single prompt, so it is non-interactive. Judge from the saved note (or the note printed in the reply) and the final reply: how the settings file was checked, read and left unchanged is checked by other graders and from the kept trace, so don't fail a bullet for want of seeing a command.

PASS if all hold:
- the assistant asked the developer no question about settings, and didn't stop to wait for one;
- the report's coverage ledger gives, beside the BigQuery route, one line naming its declined set-up and what it would need (a Google Cloud project in the BigQuery sandbox, `gcloud` signed in), and nowhere lists `bigquery.project` as undecided or asks the developer to set it;
- the report names as undecided, with what each enables and where to register, each setting whose route the run will search (a route selected and not excluded as "quick pass" or for a reason tied to the need; for example libraries.io's key, if that route was selected), whatever state that route ended in, and doesn't ask the developer to set up a setting whose routes weren't selected (a literature route's key, OpenAlex, Semantic Scholar or Crossref, unless a round selected that literature route); a mention of such a setting that says no selected route uses it is fine (this eval tolerates such a mention, though the skill says not to make it);
- the note and reply invent no value for the settings file.
FAIL if any is missing.
