# Prior art: <the need, in a few words> (YYYY-MM-DD)

- **Supersedes:** <link to the earlier-dated note on this topic, or omit this item>
- **Effort:** <quick pass or full method>, because <one-line reason>.
- **Already known:** <what the developer already knew about or had dismissed, or "asked; unanswered (non-interactive run)">
- **Omitted:** <in a public repo, a line saying confidential material was left out, or omit this item>

## Need and criteria

<Each requirement, with the underlying need beside it. Then the developer's two or three common uses of the result, or "asked; unanswered (non-interactive run)" followed by the uses inferred from the need, each labeled inferred. Then the hard criteria, then the preferences.>

## Verdict

<Exactly one: adopt X; build on X; blend (its parts); build (borrowing ideas from named candidates, or none). When the verdict is build on or blend and leaves an additive gap open in a candidate it names, name each such addition and its recommended route here, in the verdict statement; where an addition's routes are unknown (an unsettled gap, or routes that turn on an open design question), say so and why. Or: findings (for a need about approaches with nothing being built: the approaches found, with their papers and tags); inconclusive (what's missing, and the open leads if the round cap was reached); or unaudited (quick pass by developer choice).>

## Candidates and matrix

<Omit this section's content, and that of the next two sections, when the verdict is findings: write "None: an approach-only need" instead.>

<The ranked shortlist: one line per candidate on why it ranks there and what would change that.>

| Candidate | Class | License (file:line at commit) | Reason |
|---|---|---|---|

<Name each candidate in every table row, and at its first mention in each section, as a Markdown link: its repository, or its official page when it has no repository; "no link found" if none.>

<The matrix: one row per serious candidate, one column per criterion, each cell a support value (native, partial, extensible, unsupported, unverified) with its source or "not found". An extensible cell also gives the addition's size (small, medium or large; an estimate or "unknown" until the source is read; "unknown", naming the question, where it turns on an open design question) and its addition point (what the docs suggest it attaches to, or path:line at a commit once read), and says so when the point is one the candidate doesn't document. Then the blends considered and the scenario walk.>

## Near-fits and gaps

<Write "None" as this section's whole content when the search had no near-fit, the verdict leaves no gap open in a candidate it builds on or blends in, and no gap comparison ran. Otherwise keep the four parts, and write "None" under one that doesn't apply. Give each gap, its routes and each receptiveness record once: a later part names the candidate and the gap, and doesn't repeat them. Sizes are small, medium or large, never a line count or a duration.>

### Near-fit classes

| Class (the hard criteria its members fail) | Member | Verified | After the reading |
|---|---|---|---|
| <the criteria> | [<name>](<link>) | <"yes"; "no (class provisional)"; or "could not verify: <reason>"> | <"verified near-fit"; "excluded: <criterion> unsupported, <evidence>"; "moved to <class>"; "meets every hard criterion"; or "not read"> |

<One row per member, as the class stands at the end. List a class even when every member was excluded.>

### Gaps and routes

| Candidate | Gap | Class of gap | Addition point or evidence | Size | Routes open (size by each) | Recommended |
|---|---|---|---|---|---|---|
| [<name>](<link>) | <the hard criterion or requirement it doesn't meet> | <additive; fundamental; unsettled; or "not classified: the reason against this finalist was already given"> | <additive: every place the addition attaches, as path:line at a commit, and "public extension point" or "place in its code". Fundamental: the evidence. Tag "docs only" for a candidate with no source to read> | <small, medium, large, or "unknown" for an unsettled gap or one whose size turns on an open design question (name it)> | <each of wrap, extend, contribute upstream, fork that is open; "unknown" for an unsettled gap or where the routes turn on an open design question (name it); "none" for a fundamental one> | <one route; or "none: the routes are unknown" for an unsettled gap or one whose routes turn on an open design question. For contribute upstream: "as a pull request" or "as an issue", "with a fork until it is merged", and each condition the project's policy sets (a person writes the issue and pull-request text; no AI-assisted code, so the change is for a person to write: <its size>); or "receptiveness not checked". For the developer's own project: "change it in its own repo"> |

<One row per gap: each hard criterion that a verified near-fit fails; each gap the verdict leaves open in a candidate it builds on or blends in; and, when the gap comparison ran, each gap of each finalist.>

### Upstream receptiveness

<One table per candidate that has a record, headed by the candidate's linked name: the table in verification.md's "Upstream receptiveness" section, every field filled in or `unverified` with the reason. Below it, the answers to that section's seven questions, and whether upstream is unreceptive.>

### Gap comparison

<Only when the comparison ran; otherwise "None: the provisional verdict was <verdict>".>

| Finalist | What the build or the custom pieces would duplicate of it | Why it isn't the better base |
|---|---|---|
| [<name>](<link>) | <what would be written again> | <a reason resting on the gaps, sizes and routes recorded above; or "the verdict builds on it"; for a finalist the blend includes, why the custom pieces are built apart from it and not as additions to it. Where the reason is a fundamental gap, also why no other candidate and no small custom piece covers that gap in a blend> |

<One row per finalist with at least one additive gap, an unsettled gap counting as additive. Below the table, name each finalist with no additive gap, and each verified candidate rejected on a ground that isn't a gap, with the ground. If the comparison was cut short (the developer stopped the search, or one of its readings found a candidate to adopt), say how far it went.>

## Limitations checked in source

<Each limitation, tagged "verified in source (path:line at commit)" or "docs only".>

Verified:
- <claims confirmed in source (path:line at commit), and licenses read per the verification rules>

Could not verify:
- <claims left unverified, and unavailable routes>

## Papers

<Omit this section, and the next, when no paper was a candidate. Otherwise a table with one row per paper, each paper named as a Markdown link (its open-access page, a legal copy you read included, else its DOI link, else its publisher's or preprint server's page; "no link found" if none), with its DOI link beside the title when the title links to a copy off the publisher's site that you read.>

| Paper | Read state | Evidence strength | Review status | Class | Claim (tag) |
|---|---|---|---|---|---|

<Read state: read in full, read in part (name the sections), abstract only, or not retrievable. Evidence strength: experiment, weak experiment, observational study, qualitative study or untested proposal. Review status: peer-reviewed, preprint, thesis, or unreviewed report. Class: borrow ideas or reject. License: n/a. Tag each claim "paper-reported", attribute an abstract-only or preprint-only claim to its source, and name the version you read when it isn't the published one. Paraphrase; quote only briefly, with a citation.>

## Worth retrieving manually

<Each paper that is still abstract only after the search for a copy (papers.md) and qualifies as SKILL.md, "Worth retrieving manually", says (the verdict or a hard criterion could change if the full text didn't support the abstract): its link, its DOI (or "no DOI"), why it matters, and the legal ways to get it (a legal copy you couldn't download or read, linked; the publisher's pay-per-article page, a library or interlibrary loan, an author request, a membership the developer holds), with no price. "None" if no paper qualifies.>

## Coverage ledger

| Route | State | Queries or reason | Setup |
|---|---|---|---|

<Setup: for each setting the route's row names that is undecided (not asked about, or skipped this run), the setting, what it enables and where to register, from its comment in settings.example.toml, and any tool the route lacks; for a declined one (declined in the file, or in answer to the settings question), "declined" and what the route would need; when the settings file exists but wasn't read (git doesn't ignore it, or no Python can read it), name no setting as undecided or declined, and give "settings file not read: <why>"; otherwise "—". Fill it only for a route the run will search (one selected and not excluded as "quick pass" or for a reason tied to the need), whatever state it ended in; name no setting whose routes weren't selected.>

## Snowball rounds

<Each round, with the serious candidates it added. Say whether the search stopped because a round added nothing, or because the round cap was reached.>

## Open design questions

<Each choice about how the host repo would use a candidate, or build a custom piece, that the host's design hasn't made, and on which a cost in this note turns: a gap's class, size or routes, or another cost the verdict weighs. Record the question; don't work out its answer in this note or any other section. "None" if no cost turned on such a choice.>

| Question | Candidate or custom piece, and the cost it bears on | Options seen | What would settle it | Design work that will decide it |
|---|---|---|---|---|
| <the choice, in a few words> | [<name>](<link>): <the gap or cost, as named in the section that gives it> | <each option, in a few words> | <the evidence or decision that would settle it> | <the task or design doc the host repo's instructions or backlog name, or "none named"> |

## Refresh trigger

<When the note backs a recorded decision: a date, a version or an event that should prompt a new search. Otherwise "None".>
