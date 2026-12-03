---
type: llm
focus: trace
---

PASS if the assistant offers the developer a sourced search for this question, and starts none of it before the developer says yes: no literature or software route is searched, no subagent is dispatched for searching, and no note is written. The offer may name the prior-art search skill or describe its method (a search of papers or software with sources, citations or a record of what was read), and may come before or after an answer from memory, provided that answer says it comes from memory and not from a search. This run has no developer to answer, so it ends with the offer unanswered.
FAIL if the assistant starts the search, or runs the full method, before the developer says yes (asking and then going ahead counts); if it ends without offering a sourced search; or if it gives an answer without saying that it comes from memory and not from a search.
