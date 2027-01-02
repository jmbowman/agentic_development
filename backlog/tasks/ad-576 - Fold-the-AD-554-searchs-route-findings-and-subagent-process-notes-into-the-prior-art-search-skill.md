---
id: AD-576
title: >-
  Fold the AD-554 search's route findings and subagent process notes into the
  prior-art-search skill
status: To Do
assignee: []
created_date: '2026-12-29T19:11:04Z'
updated_date: '2027-01-02T00:44:54Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - AD-554
priority: medium
type: docs
ordinal: 155000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 5d1f59d7-5eeb-45e6-86e1-b98e5b50a95e
    role: created
    date: '2026-12-29'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-554 search (docs/prior-art/2026-12-25-coordination-practices-for-agents.md) ran four searchers and a step-12 pass over the literature routes, and their process notes hold route facts that skills/prior-art-search/references/sources.md, papers.md and harvester.md do not say. Walk them into the skill through its design and specs, checking each against the route as it now behaves.

Finding and reading full text: PubMed Central serves an article as HTML where its PDF endpoint returns a proof-of-work page, and its ID converter finds the article by DOI; that route supplied most of the clinical papers read. Europe PMC fullTextXML fails with HTTP 500 or 502 on a first request about half the time and usually works on one retry, and its error body is an HTML page large enough to pass a size check. Several open-access hosts refuse a script though a resolver lists the copy as open: some answer 403 to robots.txt itself, some serve a challenge page, and some disallow the agent by name in robots.txt. A HEAD request to a handle resolver follows the redirect to the repository before that host's robots.txt can be read; the redirect target has to be learned without following it. The harvester get prints only the best open-access location, so when that copy refuses there is no second one to try.

Searching: Hugging Face papers and papers.cool, queried in natural-language phrases, found most of the strongest recent agent papers that arXiv queries of ANDed terms missed. Semantic Scholar recommendations from clinical and psychology seeds returned nothing on the need, while seeds on agents were productive. Crossref query.bibliographic with topic phrases returned mostly noise and served only to confirm a DOI from a near-exact title. OpenAlex holds no abstract for many Elsevier titles, and some of its abstracts carry sentences from another paper or figures that differ from the body. A web search tool can return a model-written summary whose figures come from secondary pages, so a figure taken from it has to be attributed to the snippet. A snippet-based record for an arXiv paper can carry another paper's figures; the abstract fetched through the harvester settles it.

The harvester and its records: get runs print no ledger line and write none to ledger.jsonl; records.jsonl has no service field and ledger.jsonl keeps queries in an array, which the jq examples in briefs got wrong; a step-12 record file ended up with two shapes. Under three concurrent searches a 43-ID arXiv get hit the rate limit at the sixteenth ID.

**Why it matters:** each later search meets the same refusals and misses the same routes until the references say so.

**Why an agent:** edits to skill references and their design, from recorded notes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each fact above is checked against the route today and then stated in the reference that owns it, or dropped with the reason
- [ ] #2 The design and specs of prior-art-search are changed before the references, where a fact changes a rule
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 715eed7d-e010-4b57-bb86-aeb1c165922e
created: 2027-01-02T00:44:54Z

---

From the AD-585 search (2027-01-01). (1) General wording ("vendoring", "Renovate") found vendir, the fallback, where skill wording did not. (2) ecosyste.ms Search returned 2, 0 and 0 hits while its keyword lookups worked. (3) In a young field `pushed:>` filters out almost nothing, and a topic plus one word worked best. (4) READMEs left out limits that decided a classification; design docs, adapter code and "Known limits" sections gave them.

---
<!-- COMMENTS:END -->
