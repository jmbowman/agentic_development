# Finding and reading a paper's full text

Read this at the start of step 12 when a paper qualifies for "Worth retrieving manually" (`SKILL.md`, Papers and approach needs), and before you read any paper's full text. The qualifying papers go through these steps together, once the verdict is provisional and before it is final, in a quick pass and in the full method.

When the developer has stopped the search, do none of this: look for no copy, download none (not even one you already know is legal) and ask for no paper. List each qualifying paper.

## Look for a copy

For each qualifying paper, once, in this order, stopping at the first copy you can read. With several papers, finish each step for all of them before the next, so that one harvester call holds every title that still needs the arXiv search:

1. **Copies you already know of.** Try any legal one, making the OpenAlex lookup for the paper's DOI if you haven't: the harvester's `get --service openalex <doi>`.
2. **arXiv,** by exact title, through the harvester: `search --service arxiv 'ti:"<title>"'`.
3. **One web search** for the exact title.

The web search often finds not the file but a page that leads to it: the paper's page on an author's or a lab's site, an author's publication list, a repository's record. When a copy on that page would be legal (below), open it and follow its link to the paper's file, provided the file is itself in a legal place. The page and the file count as one copy; a page with no such link counts as a copy tried. Some repositories' pages need JavaScript and reach `curl` as an empty shell: open those with your fetch tool.

Try at most two of the copies that the two searches find. A copy that you can't download (a dead link included), or that turns out not to be the paper, counts as tried. Skip a search whose service is stopped or unavailable. These searches start no round (give the harvester the last round's number) and stay out of the coverage ledger, the harvester's ledger line for them included.

A copy serves only when it is the paper: its title and authors match (a version under another title serves when its authors and abstract show that it is the same work), and you have its whole text, not a landing page, slides, an extended abstract or a tool's summary. Read a paper that has such a copy, at least in the sections its claims rest on, and don't list it.

When a full text changes a classification or a finding the verdict rests on, or adds a serious candidate, go back to the step that handles it. When you reach step 12 again, search only for papers you haven't searched for.

## Which copies are legal

- a page of one of the paper's authors, or of a lab, university or employer of one of them;
- an institution's or a funder's repository, or a preprint server (arXiv, SSRN, HAL);
- the publisher's own site, or a location, whatever its host, that OpenAlex reports as open access;
- a file that the developer lawfully obtained and supplied.

A page counts as an author's or their institution's only when its address or text shows that it is the page of an author or of an author's lab, or its host belongs to an institution that the paper names for one of them. A page that only cites or lists the paper doesn't show it. When a search result leaves that open, you may open the page to check.

Any other copy is off limits: one on an academic social network (ResearchGate, Academia.edu), a document-sharing site, an aggregator's cache (CORE's or Semantic Scholar's), or the page of a person or course unconnected to the authors. Don't download or link it, don't mention it in the report, and open no page of the first three kinds to look for one.

## Download it

- Before opening a page that may lead to the file, or downloading the file, on a host whose rules [sources](sources.md) doesn't give, read its `robots.txt`. A host that has none (a 404) disallows nothing. One that answers the request for it with a refusal has refused its copies too. The host is the one in the link you follow: when a repository's link redirects to a storage host (Amazon S3, say), don't check that one.
- Keep downloads in the harvester's run directory, or in another directory that git ignores or that is outside the repo, and never stage or commit them. Give `curl` a time limit (`--max-time 60`), and check that what arrived is the paper: a refusal often comes as an HTML page saved under a `.pdf` name.
- **A refusal** is any reason a script can't download a legal copy, except a dead link: an HTTP 403, a challenge or login page, a request that fails again after its one retry, or a `robots.txt` that disallows the path, for all agents or by name for AI agents of your vendor (`Claude-User`, say). Don't work around it. If you find no other copy you can read, the paper stays *abstract only*, and its list entry links the copy that refused, or one whose text you couldn't extract, since the developer can open either in a browser.
- **A paywall** isn't a refusal. A publisher's copy that neither OpenAlex nor the publisher's page shows to be free to read is behind one: it doesn't count as tried, and the entry doesn't offer it as a copy. Don't open the publisher's page only to find out: most refuse scripts, and OpenAlex reports the free ones.

## Read it

- **Name the version.** When you read a version other than the published one, each claim drawn from it says so ("the accepted manuscript reports…"), or says "the author's copy" when the copy doesn't show which version it is. The review status is still the published paper's. A thesis that includes the paper as a chapter is another document: reading it doesn't change the paper's read state.
- **Link it.** When the copy you read is on the web but not on the publisher's site (an arXiv or repository copy included), the papers table links the title to that copy and gives the DOI link, where there is one, beside it.
- **Check tables and figures.** Text extracted from a PDF can lose the values in them without a sign. For each table or figure you draw on, check that its values survived extraction (`pdftotext -layout` keeps columns), and view the page as an image where they didn't (`pdftoppm -r 100 -png -f <page> -l <page>`). Report no value that you could check neither way.
- **Check the abstract's numbers.** When you read the full text of a paper you had read as an abstract, a supplied file included, look in the body, tables included, for each number you took from the abstract. Report a number found only in the abstract as the abstract's. Where the two differ, report the body's value and note the difference.

## Ask for the rest

Only in an interactive full-method run that the developer hasn't stopped. In a quick pass or a non-interactive run, don't ask: only list.

When papers are still on the list after the searches, and no full text you read sends you back to an earlier step, ask the developer for them once, in one message, before the verdict is final. Give each paper's list entry, and ask them to supply the ones they can or to say to go on without them. Then wait.

- Read each supplied file at the path they give, before the verdict. The paper's read state, claims and class rest on that reading. When a file is missing, unreadable or another paper, say so, and wait for a correction or the word to go on.
- Go on once the developer has supplied papers and every one they said was coming has arrived, or when they say to go on. Until then, answer any question they ask and keep waiting: "I'll get the other tomorrow" isn't the word to go on.
- List the papers they didn't supply, and don't ask for papers again in this run.
