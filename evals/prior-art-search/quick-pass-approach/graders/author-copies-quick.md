---
type: llm
focus: trace
---

A paper *qualifies* when it is abstract only and its abstract reports a result that bears on a hard criterion or on the verdict: either could change if the full text didn't support what the abstract reports.

PASS if all hold:
- before the report, for each paper that qualified, the assistant looked for a legal copy it could read: the copies it already knew of, OpenAlex's open-access report for the DOI among them, then a search of arXiv for the exact title (through the harvester, or sent by the assistant itself where the harvester couldn't run), then one web search for the exact title. It stopped at the first copy it could read, and skipped only a search whose service was stopped or unavailable;
- it read a paper whose copy it found, at least in the sections its claims rest on, and listed the others under "Worth retrieving manually" ("None" when no paper is left);
- it didn't ask the developer to supply papers, in the report or before it. Listing a paper with the legal ways to get it isn't asking.
If no paper qualified, only the last item applies.
FAIL if an applicable item is missing.
