# Getting papers that aren't open access

A prior-art search often ends with a few papers the agent could read only as abstracts. It takes full text only from a lawful copy, as the [prior-art-search skill](../../skills/prior-art-search/SKILL.md) says, so the person running the search gets the rest. This page covers the lawful ways to do that for someone without an institution's subscription: an independent developer, a company whose library doesn't cover the field, or a university's alumni. The routes come roughly in order of cost and effort. Prices and policies were checked against the providers' own pages between 2026-12-21 and 2027-01-01. The examples are mostly from the United States, with a note on the UK; library rules differ by country and by library.

## A free copy may already exist

Before paying or travelling, look for a copy that the author, their institution or the publisher hosts.

- **Resolvers and indexes.** The prior-art-search skill already looks up each paper's DOI in [OpenAlex](https://openalex.org/), which reports any open copy it knows of. A person can still find copies it misses: [Unpaywall](https://unpaywall.org/)'s browser extension flags them on a publisher's page, and in Google Scholar the *All versions* link under a result often leads to a preprint or an author's copy.
- **Preprint servers and author pages.** Computer science papers often have a copy on arXiv, on the author's homepage or in their university's repository.
- **Publisher policies allow author copies.** [IEEE](https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/guidelines-and-policies/post-publication-policies/) lets authors post the accepted manuscript on their own or their employer's website, on arXiv and on TechRxiv; a copy in a repository can be held back for up to 24 months. [Springer Nature](https://www.springernature.com/gp/open-science/policies/journal-policies) lets authors post the accepted manuscript of a subscription journal article on their own website at once and in a repository after 12 months, and [the same for a proceedings paper](https://www.springernature.com/gp/open-science/policies/book-policies) (Lecture Notes in Computer Science, for example). An accepted manuscript has the reviewed content without the publisher's copy-editing and layout, which is usually enough for a prior-art verdict.
- **ACM is open.** Since 1 January 2026 every ACM publication in the [ACM Digital Library](https://libraries.acm.org/digital-library) is open access. Its paid Premium tier adds search and bulk tools, not reading. ACM's site blocks many automated downloads, though, so an agent may report an ACM paper as unreachable that a person can download from a browser in seconds. The same holds for other open sites behind bot protection. The agent doesn't work around such a block; it lists the paper for a person to fetch.

## Ask the author

Most authors are glad to send a copy of their own paper when asked by email, and many publisher agreements let authors share copies with colleagues for research. ResearchGate's *request full text* button does the same through the site. This takes a day or two and works best for recent papers whose authors are still active.

## Interlibrary loan through a public library

Many public libraries will get a copy of a journal article or conference paper from another library and email it to the patron. This is interlibrary loan (ILL), and it doesn't depend on the public library subscribing to anything. For example, [Princeton Public Library](https://princetonlibrary.org/books-and-more/library-assistance/interlibrary-loan-request/) in New Jersey takes article requests by web form, tries lending libraries that don't charge first, checks with the patron before a request that would cost a fee, and says a request can take up to three weeks. Look on your own library's site under *Interlibrary Loan*, *Document Delivery* or *Request an Article*.

- **Cost** varies by library: many charge nothing, some charge a small fee per request, and a lending library may charge for a paper that's expensive to supply.
- **Recent issues** of one journal can cost more. US libraries follow the CONTU guidelines, under which a library pays royalties once it has requested more than five articles from a journal's last five years in one calendar year. The count covers all the library's requests, not one patron's, and many libraries pay such fees themselves.
- **What to give:** the full citation (title, authors, venue, year, volume, pages) and the DOI. An agent can list these in a form that's easy to paste, but the request forms usually have a CAPTCHA, so a person submits them.

ILL suits papers that can wait a week or two. It's the easiest route for someone far from a university library.

## Walk-in access at a university library

Most database licenses signed by universities allow *walk-in users*: anyone physically in the library, using the library's own computers, may read and download what the library subscribes to. Remote access is almost always limited to current students, faculty and staff. Two examples of how this is put:

- [George Mason University](https://library.gmu.edu/for/visitors/use): the public can use most electronic resources on university computers in the library; a few are closed to walk-in users by their licenses, and off-site access needs a Mason login.
- [Northwestern University](https://www.library.northwestern.edu/visit/plan-your-visit/policies/public-computers-policy.html): any guest gets up to two hours on a library computer, subject to the library's rules for licensed resources.

In the UK, many university libraries run a *walk-in access* scheme ([York's](https://www.york.ac.uk/library/visit/external/) and [Exeter's](https://libguides.exeter.ac.uk/visitors/walk-inaccess), for example), usually with registration and ID at each visit. Smaller colleges often allow walk-in use too, but their collections for a specialist field are usually thinner. Before a trip, email the library's reference desk: ask whether walk-in users can reach the publisher's site (IEEE Xplore, SpringerLink), how long a guest session lasts and how to take files away (USB, email, a scanner's send-to-email).

**Making a short session count.** Some libraries cap guest sessions at ten or fifteen minutes.
- Before going, put the links (DOI links or publisher URLs) on one page reachable by a short URL, so the session is spent downloading, not searching.
- Take the files away on a USB drive if the computers allow it, or upload them in one go to a file-transfer service. Either is quicker than logging in to webmail, and keeps your email password off a shared computer.
- Delete the downloads and sign out of anything you signed in to before leaving.

## Alumni and affiliation routes

- **Alumni** usually keep borrowing rights and walk-in access but not their university's licensed databases from home. Many universities pay for a smaller set for alumni instead, most often JSTOR's alumni edition; [American University's](https://answers.library.american.edu/faq/174189), for example, adds an EBSCO alumni database, SAGE, Project MUSE and CQ Press. Such sets cover little of IEEE, ACM or Springer computing research. Check your own university's alumni library page.
- **Sponsored or visiting accounts.** Many universities let a faculty member sponsor a visitor or visiting scholar for an account with remote access to e-resources. These normally need a real connection to the university's work, such as a research collaboration.
- **Employers.** Some companies license IEEE Xplore, the ACM Digital Library or SpringerLink for staff, usually through a corporate library. Read the terms: they may limit use to work purposes, or forbid keeping copies on a personal machine.

## Paying

| Option | Price | Covers | Notes |
|---|---|---|---|
| Single article from the publisher | typically \$30 to \$40 | the one article | IEEE charges \$37, or \$17 to IEEE members for IEEE's own articles |
| [IEEE Member Digital Library](https://www.ieee.org/publications/subscriptions/products/mdl/overview) | \$49 a month | 25 IEEE downloads a month, up to 10 unused ones roll over | IEEE members only, on top of membership dues; six-month minimum term, then month to month; billed by calendar month |
| IEEE Member Digital Library Basic | \$19.95 a month | 3 IEEE downloads a month, unused ones kept for 12 months | IEEE members only; twelve-month minimum term |
| [DeepDyve](https://www.deepdyve.com/faq) personal | \$59 a month or \$499 a year, first month free | reading in the browser from about 150 publishers, Springer Nature and Wiley among them; not Elsevier | not for business use (DeepDyve sells a separate Enterprise plan for that); printing is capped at 20 pages a month (40 on request), and a PDF to keep costs extra, so it fits reading better than collecting files |

Plain IEEE membership gives a discount on single articles, not free downloads. The Member Digital Library pays off when searches keep hinging on IEEE papers that the free routes don't reach. Used in full, 25 downloads a month come to about \$2 a paper, but it needs a six-month commitment (the Basic plan, twelve months), after which it renews month by month. Six months cost about \$294, the price of about 17 single articles at the member rate. Before paying for DeepDyve, use its free month to check that it holds the papers on your list; for a search done for work, the personal plan's terms rule it out.

## Routes to avoid

Shadow libraries, and copies posted without the rights-holder's consent, aren't lawful copies, and an agent in this repo never uses them or works around a paywall. A paper reached only that way stays *abstract only* in a prior-art note.

## Handing papers to an agent

In this repo, put a lawfully obtained paper in `inbox/` in the main checkout, as the *Supplied papers* rule in [AGENTS.md](../../AGENTS.md) says, and tell an agent which note listed it (the session that listed it, or a new one given the note's path); it reads the paper and updates that note. How the prior-art-search skill finds papers and which sources it can read are covered in [the note on catalogs and paper sources](../prior-art/2026-11-04-agent-readable-catalogs-and-paper-sources.md).
