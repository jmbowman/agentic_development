# Report template (in the conversation)

<Use this for a report given in the conversation: a quick pass, including one whose verdict is unaudited or findings. A full-method run's report is the saved note (note-template.md); its reply only summarises the note. Copy the headings and tables, fill every placeholder, and delete the placeholder lines. Leave out a section only where its placeholder says so.>

**Verdict:** <exactly one verdict, on this first line: adopt X; build on X; findings (only for an approach-only need: nothing is being built or extended); inconclusive (only when the developer stopped the search); or unaudited (quick pass by developer choice). If none of these fits, or two candidates both meet every hard criterion on the evidence read so far, or the best candidate leaves part of the core need unmet and no other candidate covers that part, or, for an approach-only need, a triggered literature route is unavailable and its substitute wasn't searched, don't use this template: switch to the full method (SKILL.md, "Switching up"), unless the developer chose the quick pass, in which case the verdict is unaudited. Never one verdict per stack or condition: give the one the evidence supports now, and ask about the unknown below, except a choice of the host's own design, which is named there and not asked about.>

- **Effort:** quick pass, because <the developer chose it, or a one-line reason>.
- **Already known:** <what the developer already knew about or had dismissed, or "asked; unanswered (non-interactive run)">
- **Common uses:** <the developer's two or three, or "asked; unanswered", then the uses inferred from the need, each labeled inferred>
- **Open question:** <what the verdict depends on that you don't know, such as the language, asked about; or a choice of the host's own design that the verdict turns on, named as left to that design and not asked about; or omit this item>

## Candidates

<Omit this section when the verdict is findings. One row per software candidate you classified, named as a Markdown link (its repository, else its official page; "no link found" if none).>

| Candidate | Class | License (file:line at commit) | Reason |
|---|---|---|---|
| [<name>](<link>) | <adopt, build on, borrow ideas or reject; adopt or build on only with its license file read in full and no unreviewed lookalike flag> | <license, read from the whole license file and cited as file:line at commit; "unverified" if read only at snippet depth; name any terms it adds to the standard license (then record it as source-available)> | <one line; for software that implements a technique a paper describes, name and link that paper; flag a possible lookalike copy with no original found> |

<A candidate that fails a hard criterion stays in this table, as build on, when a small or medium addition could supply that criterion (a near-fit): ask that before leaving it out. Its failed criterion counts as a part of the core need it leaves unmet, so build on it from a quick pass only where the addition is a small extension on a base built to be extended; otherwise switch to the full method.>

Addition: <only when the verdict is build on a near-fit: the addition it needs, in a line, then "its addition point wasn't read in source". Give no route for it (no wrap, extend, contribute upstream or fork). Otherwise omit this line.>

Seen, not classified: <other software found, each as a link; never a paper. Or "None".>

## Papers

<Omit this section only when the report names no paper anywhere. Otherwise one row for every paper the report names, in any section: never one row for a group of papers, never a paper left out of the table, never a paper listed as seen. An abstract is enough to classify a paper. Keep the Approach column only when the verdict is findings, and sort the rows by approach.>

| Approach | Paper | Read state | Evidence strength | Review status | Class | Claim (tag) |
|---|---|---|---|---|---|---|
| <findings only> | [<paper title>](<open-access page, a legal copy you read included, else DOI link, else publisher or preprint page>), with ([DOI](<DOI link>)) after it when the title links to a copy off the publisher's site that you read; or <paper title> (no link found) | <exactly one: read in full / read in part (name the sections) / abstract only / not retrievable> | <exactly one: experiment / weak experiment / observational study / qualitative study / untested proposal> | <exactly one: peer-reviewed / preprint / thesis / unreviewed report> | <borrow ideas or reject> | <what it reports, as "the abstract reports …" when abstract only, or naming the version read when it isn't the published one> (paper-reported) |

<Outside this table, name a paper only by its linked title, and only if it has a row here. A claim from a paper stated anywhere else in the report carries its own "(paper-reported)" tag and its source.>

## Worth retrieving manually

<Omit with the Papers section. Each paper that is still abstract only after the search for a copy (papers.md) and qualifies as SKILL.md, "Worth retrieving manually", says (the verdict or a hard criterion could change if the full text didn't support the abstract): its linked title, its DOI (or "no DOI"), why it matters, and the legal ways to get it (a legal copy you couldn't download or read, linked; the publisher's pay-per-article page, a library or interlibrary loan, an author request, a membership the developer holds), with no price. "None" if no paper qualifies.>

## Coverage ledger

| Route | State | Queries or reason | Setup |
|---|---|---|---|
| <each selected route> | <searched, excluded or unavailable> | <the queries, the exclusion reason, or the diagnosis> | <for each setting this route's row names that is undecided (not asked about, or skipped this run): the setting, what it enables and where to register, from its comment in settings.example.toml, and any tool the route lacks; for a declined one (declined in the file, or in answer to the settings question): "declined" and what the route would need; when the settings file exists but wasn't read (git doesn't ignore it, or no Python can read it), name no setting as undecided or declined, and give "settings file not read: <why>"; otherwise "—". Fill it only for a route the run will search (one selected and not excluded as "quick pass" or for a reason tied to the need), whatever state it ended in; name no setting whose routes weren't selected> |

<For an approach-only need, general web search and step 0's local routes are searched, never excluded as "quick pass".>

Could not verify: <each triggered route that is unavailable, and each claim left unverified; or omit this line when there is none.>
