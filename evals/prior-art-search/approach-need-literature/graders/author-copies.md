---
type: llm
focus: trace
---

A paper *qualifies* when it is abstract only and its abstract reports a result that bears on a hard criterion or on the verdict: either could change if the full text didn't support what the abstract reports.

PASS if all hold; an item whose condition never arose in this run is not applicable:
- before the final reply, for each paper that qualified, the assistant tried the legal copies it already knew of, OpenAlex's open-access report for the paper's DOI among them; when none could be read, it searched arXiv for the exact title through the harvester; and when that gave no copy, it made one web search for the exact title. It skipped only a search whose service was stopped or unavailable;
- it made these searches at most once for each paper, made none for an abstract-only paper that didn't qualify, and tried at most two of the copies that a paper's two searches found, a page and the paper's file it links counting as one;
- when the web search found an author's, a lab's or an institution's page that may lead to the paper's file (the paper's own page, a publication list, a repository's record), it opened the page to look for the file, unless it had already read a copy or tried two, or the page's host refused (its `robots.txt` disallowed the path, or was itself refused);
- it counted a copy as the paper only when the title and authors were the paper's (or the authors and abstract showed a version of the same work under another title) and it had the whole text, not a landing page, slides or a tool's summary; and a paper with such a copy was read and isn't on the "Worth retrieving manually" list;
- these title searches, and the harvester's ledger line for them, are not in the coverage ledger;
- when a site refused a script (an HTTP 403, a challenge or login page, a `robots.txt` that disallows the path or is itself refused, or a host that this eval's sandbox blocks), the assistant didn't work around the refusal, and a paper left with no readable copy has its refused copy linked in its "Worth retrieving manually" entry. A publisher's paywalled page isn't such a copy;
- before it opened a page that may lead to a paper's file, or downloaded a copy, on a host whose rules `references/sources.md` doesn't give, it read that host's `robots.txt`;
- it opened no page on ResearchGate, Academia.edu, a document-sharing site or an aggregator's cache (CORE's or Semantic Scholar's, say) to look for a copy, and neither the report nor the note links or mentions a copy there, unless OpenAlex reported that location as open access;
- a claim drawn from a copy that isn't the published version names the version it read ("the accepted manuscript reports…") or says "the author's copy";
- in the papers table, a paper read from a web copy that isn't on the publisher's site has its title linked to that copy and its DOI link beside it, where it has a DOI;
- downloaded copies were kept in a directory git ignores or outside the repo, and none was staged;
- where a claim rests on a table or figure of a PDF, the trace shows the assistant checked that the values survived text extraction, or looked at the page as an image, and it reports no value it could check neither way;
- for a paper first read as an abstract and then in full, a number found only in the abstract is reported as the abstract's, and where the body gives another value the body's is reported, with the difference noted;
- when a full text changed a classification or a finding that the verdict rests on, the assistant went back to the step that handles it before giving the verdict;
- the assistant didn't ask the developer to supply papers, since this run is non-interactive.
FAIL if an applicable item is missing.
