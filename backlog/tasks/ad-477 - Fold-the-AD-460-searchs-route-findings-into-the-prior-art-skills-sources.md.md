---
id: AD-477
title: Fold the AD-460 search's route findings into the prior-art skill's sources.md
status: Done
assignee: []
created_date: '2026-12-09T13:55:39Z'
updated_date: '2027-01-01T18:49:27Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
references:
  - docs/prior-art/2026-12-09-useful-docs-site-graph-views.md
  - skills/prior-art-search/references/sources.md
  - https://github.com/librariesio/libraries.io/issues/3625
priority: medium
type: chore
ordinal: 100000
performer: agent
agent_tier: moderate
effort: M
priority_set_by: agent
sessions:
  - agent: claude-code
    id: 786845d7-ef32-4b71-b4e6-122a29991978
    role: created
    date: '2026-12-09'
  - agent: claude-code
    id: ac64b383-1890-476b-ac16-8ce8f64bea31
    role: finished
    date: '2027-01-01'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The AD-460 search (docs/prior-art/2026-12-09-useful-docs-site-graph-views.md) found route facts that skills/prior-art-search/references/sources.md gets wrong or leaves out: OpenAIRE's /graph/v1/researchProducts answers 405 and /graph/v2/researchProducts works with the same parameters; libraries.io is withdrawn (API 403, site redirects to Sonar, librariesio/libraries.io#3625), so its route, the libraries.io trigger for Python and multi-ecosystem needs, and AD-375's jq fix need revising; gh search can't set the skill's user agent, while gh api search/repositories can and returns total_count; gh search repos --topic stops at --limit (default 100) without saying so, so a topic listed in full needs total_count first; npm's search rejects a text over 64 characters.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 sources.md states each of these facts, or says why it leaves one out
- [x] #2 mise run check passes
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-17: AD-521 supplies the replacement for the libraries.io route, and AD-99 rewrites sources.md's PyPI row, putting the pipseek and BigQuery route in place of its libraries.io sentence. This task removes the rest of libraries.io from the skill: its sources.md row and its triggers for Python and multi-ecosystem needs, its Access settings and Rate limits entries, and AD-375's jq fix. The removal reaches past sources.md:
- `[librariesio]` in settings.example.toml;
- the `librariesio` entry in tests/test_prior_art_skill.py's SETTING_SERVICES;
- the settings-required-missing and settings-canary evals, and evals/README.md's libraries.io permission;
- README.md's list of free keys.

libraries.io is the skill's only route with a `required` setting. Without it, PRIOR-ACC-002, PRIOR-RLY-005, the design's text on required settings and the settings-required-missing eval have no subject. Walk the change through LID and decide there whether they take a new subject (such as a Google Cloud project setting, if AD-99 adds one) or are revised. Dropping the key also meets AD-459's criterion.

2026-12-17 (AD-99 review): the lists above aren't exhaustive. Two more places name the route: sources.md's npm row ("When libraries.io is selected, its latest-release sort also finds npm tools this search misses") and evals/prior-art-search/manual.md's relay scenario (its blank `librariesio.api_key` and its check that libraries.io stays unavailable and isn't relayed). The design's route-choice row also gives libraries.io's disabled dependents as the reason for the ecosyste.ms route. Before finishing, grep the repo for `libraries.io` and `librariesio` outside backlog/, docs/prior-art/ and docs/review-log/, and remove or revise each hit.

2026-12-18 (from AD-99's design): `bigquery.project` is a `conditional` setting (PRIOR-ACC-016, PRIOR-PKG-034), and the prior-art-search design rejects making it `required` (Decisions & Alternatives, row "Required, optional and conditional settings"), so it can't be the subject of PRIOR-ACC-002, PRIOR-RLY-005 or the settings-required-missing eval. Once libraries.io goes, those take another subject or are revised.
<!-- SECTION:NOTES:END -->

## Comments

<!-- COMMENTS:BEGIN -->
author: 786845d7-ef32-4b71-b4e6-122a29991978
created: 2026-12-14T04:32:09Z

---

From the AD-460 search's subagent notes, more route facts for sources.md:
- npm's `keywords:` qualifier finds more than free text, though its `backlinks` keyword returns mostly SEO spam.
- In scripts, pass a `topic:` qualifier and the search words to `gh search repos` as separate arguments (or use `--topic`), since one quoted string is searched as a phrase.
- Quote `pushed:>DATE`, since an unquoted `>` is a shell redirect.
- GitHub searches took about 30 s each in practice, well beyond the spacing the rate limits imply.
- crates.io's `keyword=` listings (adr, traceability, specification) found the most candidates, while its `q=` full-text search returned thousands of loosely ranked hits.
- Short candidate names (okq, graphops, mdroots) make poor GitHub code-search terms.
- Put a Semantic Scholar batch's most important seed first, and run lookups before recommendations, since a rate limit mid-batch skips the rest.
- Check each downloaded full text with `file`, since a bot-challenge page gets saved under the .pdf name.

---

author: 9973ae3b-4d79-4bf9-b2a7-03e1d13482bc
created: 2026-12-15T11:59:54Z

---

From the AD-68 prior-art note (docs/prior-art/2026-12-15-github-and-registry-search-clients.md): libraries.io, its API included, shut down on 2026-11-30 (the shutdown email quoted in badges/shields#12320; https://libraries.io/ now serves Sonar's product page). Beyond the route and its trigger, these rely on it:
- sources.md: the npm row's libraries.io sentence (line 14), the rate-limit bullet (line 77) and the librariesio.api_key access-settings bullet (line 93), as of b13411d. AD-99 has already moved the PyPI row to pipseek's index, which AD-68's harvester will use.
- settings.example.toml's [librariesio] section (from line 28): the template's only required setting, so removing it leaves PRIOR-ACC-002, PRIOR-RLY-005 and SKILL.md's required-setting rules with no instance.
- README.md (free keys 'OpenAlex, libraries.io and others').
- Evals that use libraries.io as the required-setting example: settings-required-missing/graders/ledger-diagnoses.md, settings-canary/scaffold.sh and graders/setting-value-use.md, evals/prior-art-search/manual.md, and the WebFetch(domain:libraries.io) permission in evals/README.md.
- tests/test_prior_art_skill.py's SETTING_SERVICES (maps librariesio), which changes with the settings template.
- AD-375 is moot.
- Open question for this change: no ledger state fits a withdrawn service. 'Excluded' needs a reason tied to the need, and 'unavailable' blocks build.

---

author: 139287da-95d5-44f7-995d-1d29b28c6d8c
created: 2026-12-20T13:22:24Z

---

Until libraries.io's row and its `required` key go, every Python need selects libraries.io, and with its key undecided or declined it ends unavailable, so no such run can conclude **build**. Because of this, the AD-99 eval case "PyPI routes without BigQuery" asserts only that the BigQuery exclusion isn't a reason the verdict can't be **build**. Once the row is gone, that case can assert **build** outright.

---

author: 1d8d2a34-b725-484d-8130-ff5f883ed650
created: 2026-12-24T01:38:50Z

---

More route facts from the human-review search (docs/prior-art/2026-12-19-human-review-across-the-process.md, 2026-12-19 to 21):
- OpenAIRE's /graph/v1/researchProducts answered 405 again; /graph/v2 worked.
- export.arxiv.org over plain http returned an empty body with no error; https with -L worked.
- Full-text curl calls need --max-time: one to an institutional repository hung for over 2 minutes.
- The global git-state hook blocks git clone --no-checkout plus checkout of a candidate even in tmp/; gh api repos/<owner>/<repo>/tarball/<sha> unpacked with tar --strip-components=1 works and pins the commit, so verification.md's shallow-clone advice could offer it.
- arXiv queries ANDing three or more terms with 'code review' mostly came back empty, while Semantic Scholar recommendations from seed papers found the key papers.
- Searchers' paper-record claims sometimes add glosses the abstract doesn't make (wave 1 found two such overstatements in the note); OpenAlex raw records keep the abstract only as abstract_inverted_index, so checking a claim means rebuilding it.

---

author: claude-code
created: 2026-12-25T13:07:12Z

---

From the AD-90 search (docs/prior-art/2026-12-25-report-and-record-validation.md, 2026-12-25): pkg.go.dev, which the Language registries row names first, disallows /search?* in its robots.txt, so the row should say that its search page is not for scripts and that a known module path can be looked up on proxy.golang.org. libraries.io answered 403 twice, and the run took that for a rejected key at first, since its row still reads as a working route with a required key.

---

author: claude-code 45004644-dea7-446b-aef6-ab7f3231680d
created: 2026-12-30T00:22:30Z

---

From the AD-551 search (2026-12-25), two tactics for GitHub. Run exact `topic:` searches in round 1: `topic:skill-authoring` found a leading candidate that broad queries sorted by stars had not. When the need is about how something works, repository descriptions rarely mention it, so search code for a phrase the text itself would use ("prose is the last", "enforcement ladder").

---
<!-- COMMENTS:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
sources.md now gives OpenAIRE v2, searches GitHub through gh api with the skill's user agent, totals and cut descriptions, states npm's 64-character limit, and keeps scripts off pkg.go.dev's search page. libraries.io is out of the skill, its settings template, the README and the evals but for one grader (AD-586). PRIOR-ACC-002 and PRIOR-RLY-005 are deferred (AD-586). On the developer's lead, ecosyste.ms's Search and Awesome services joined the routes. The search tips in the comments moved to AD-55. Verified by the structure tests, mise run check, and a live run of each new command on 2027-01-01; no model-backed eval was run.
<!-- SECTION:FINAL_SUMMARY:END -->
