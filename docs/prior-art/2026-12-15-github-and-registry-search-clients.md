# Prior art: GitHub and package-registry search clients for the harvester (2026-12-15)

**Verdict:** unaudited (quick pass by developer choice). Two candidates for the GitHub requests meet every hard criterion on the evidence read. One is the harvester's own rate-limited `requests` session, which is native to its stack. The other is [github3.py](https://github.com/sigmavirus24/github3.py), which takes a caller's `GitHubSession` that the limiter adapter can be mounted on. Under the full method, two such candidates would have switched the search up. The evidence leans towards the native session for GitHub, npm and crates.io, and towards [pipseek](https://github.com/ohmybahgosh/pipseek)'s published daily index as the PyPI route's data.

- **Effort:** quick pass, because the developer chose it (AD-68 asks for "a quick prior-art pass first").
- **Already known:** the developer expected a few obvious GitHub client libraries ([githubkit](https://github.com/yanyongyu/githubkit), [PyGithub](https://github.com/PyGithub/PyGithub), [ghapi](https://github.com/AnswerDotAI/ghapi)) and thought libraries.io was gone after Sonar's acquisition. The [harvest pipeline note](2026-11-07-search-harvest-pipeline.md) chose "our own clients for GitHub and the package registries" but searched mainly for literature tools. It listed [ghx](https://github.com/brunoborges/ghx) as borrow ideas (a machine-wide broker in front of `gh`), which this pass checks again below.
- **Common uses** (proposed at intake; the developer accepted them):
  - U1: round-1 GitHub repository searches in both sorts, with topic discovery;
  - U2: snowball searches by a candidate's name or topics, and GitHub code search;
  - U3: keyword searches of the package registries (npm, crates.io, PyPI).
- **Open question:** left to the harvester's design: whether a GitHub client library's typed models and pagination are worth a second dependency stack beside the session the harvester already paces. The harvester writes raw JSON to disk either way.

## Need and criteria

The [harvester](../intent/prior-art-search/prior-art-search-design.md#harvester) gains the software routes. The developer has already ruled that the code goes into `harvest.py`, split into submodules; that GitHub is reached over REST; and that only the script reads the token (`gh auth token` or `GITHUB_TOKEN`), never the agent.

| Requirement | Goal or means? | Underlying need |
|---|---|---|
| A GitHub client library | means | N1: send GitHub's three search requests (`search/repositories`, `search/topics`, `search/code`), with pagination, through the harvester's shared limiter and its outcome rules |
| The script inserts the token | goal | N2: the token is never printed, logged or seen by the agent |
| A PyPI search avenue | goal | N3: keyword search over PyPI's projects from a script, since PyPI's search page blocks scripted clients |
| An existing harvester for software routes | means | N4: pacing, raw results on disk and ledger lines, already built |

Hard criteria:
- **H1:** a license that allows use beside an Apache-2.0 skill.
- **H2:** every request it sends can pass through the harvester's limiter adapter (a `requests` `HTTPAdapter`), natively or by a small addition at a public point.
- **H3:** keeps the token out of logs and output.

Preferences: a commit or release in the last 12 months; few dependencies; no retry logic of its own that would have to be disabled, since the harvester owns retries.

## Candidates

| Candidate | Class | License (file:line at commit) | Reason |
|---|---|---|---|
| The harvester's own session ([paper-search-mcp fork](https://github.com/jmbowman/paper-search-mcp)'s `http_limits.make_session()`) | build on | MIT (read in the [harvest pipeline note](2026-11-07-search-harvest-pipeline.md)) | Native. Its adapter paces each request to a host that has a registered limit (`http_limits.py:189-201` at `155f360`), and the harvester already sends OpenAlex lookups through it. The GitHub and registry hosts aren't registered yet: the harvester adds them with `register_service_limit` (`:53`), as it does for its literature hosts (`harvest.py:1718-1729`). H3 holds because the harvester writes no request headers anywhere (the design's Redaction paragraph), and the token travels only in a header. Its redaction step replaces only values from the settings file, though, and the token comes from `gh auth token` or `GITHUB_TOKEN`. So the harvester must add the token to the redactor's values (a small addition) before the step covers it. Three GET endpoints and `Link` pagination need no new dependency |
| [github3.py](https://github.com/sigmavirus24/github3.py) | build on | BSD-3-Clause, LICENSE:1-3 at 9eeac0d (matches the canonical text) | `GitHub(session=...)` takes a caller's session (`src/github3/github.py:62-79`), which must be its own `GitHubSession` (`session.py:66`), since requests call `session.build_url` (`models.py:229-231`). A plain `make_session()` session won't do, but the limiter adapter mounts on a `GitHubSession`. It has no retries or sleeps of its own: a `grep` for sleep, Retry and max_retries over `src/github3/` found none. On H3, it logs URLs and call kwargs at debug level (`models.py:208-226`), never the session's auth. Its `TokenAuth.__repr__` shows the first 4 characters of the token (`session.py:46-48`), which for GitHub tokens is the type prefix. It has no topic search method, and no release since 4.0.1 (2023-04-26), though it had commits in 2026-04 |
| [PyGithub](https://github.com/PyGithub/PyGithub) | build on (near-fit) | LGPL-3.0, COPYING.LESSER:1-2 at c46b502 (matches the canonical text, apart from an `http` URL) | Covers all three searches (`github/MainClass.py:718,854,954`). On H3, its debug log masks the auth header (`github/Requester.py:1492-1517`). Its session and adapter are built inside `HTTPSRequestsConnectionClass` (`github/Requester.py:147-191`), so mounting our adapter goes through the classmethod `Requester.injectConnectionClasses` (`:307-316`). Its docs weren't checked for it, so until they are, treat the addition as resting on undocumented internals that an upgrade can break. Its own retries and throttling would have to be turned off. LGPL is acceptable as an unmodified run-time dependency |
| [githubkit](https://github.com/yanyongyu/githubkit) | build on (near-fit) | MIT, LICENSE:1-3 at cd892a9 (matches the canonical text) | Takes an `httpx` transport (`githubkit/config.py:27-28`), not a `requests` adapter, so the limiter needs an `httpx` transport wrapper (a medium addition). Brings in httpx, hishel, pydantic and anyio, and its `auto_retry` must be turned off. H3 `unverified` (its logging wasn't read) |
| [ghapi](https://github.com/AnswerDotAI/ghapi) | reject | Apache-2.0, LICENSE:1-3 at 4a1a48a (matches the canonical text) | Sends through `fasttransport` (`ghapi/core.py:20`), a third HTTP stack, so the limiter would have to be ported to it |
| [pipseek](https://github.com/ohmybahgosh/pipseek)'s `index` release | adopt (as data) | GPL-3.0, LICENSE:1-2 at dfd40cc (matches the canonical text). That covers its code, which the harvester wouldn't use; the index file states no license of its own | `pypi-index.tsv.gz`, 38 MB with a SHA-256 file, holds name, serial, summary and keywords for every PyPI project. It is rebuilt daily from PyPI's Simple and JSON APIs (README, "Where the data comes from"). The copy fetched on 2026-12-15, updated that morning, had 967,518 project rows after its header line, 891,540 of them with a summary. Matching is only as good as those summaries, which are often terse. Summaries and keywords matching "github" with "api client", "rest client" or "sdk" gave 148 rows: GitHubKit ("GitHub SDK for Python") among them, but not ghapi ("A python client for the GitHub API"), PyGithub ("Use the full Github API v3") or github3.py ("Python wrapper for the GitHub API"). Widening the second term to "api" gave 677 rows with ghapi, PyGithub and github3.py, but not GitHubKit, whose summary and keywords ("github, octokit") don't contain "api". Only the two queries together (771 rows) found all four. `tmp/prior-art-68/raw/pypi-index-q1.txt` and `-q2.txt` record each command and its output. So a search needs broad terms and their variants ("api", "sdk", "client"), run together, and the agent filters what comes back. Risks: one maintainer, a project created 2025-02, and no stated data license, so the harvester downloads the file to the user's cache rather than redistributing it |
| [sprat](https://github.com/bwoodsend/sprat) | borrow ideas | BlueOak-1.0.0, LICENSE:1-3 at e8554d3 (matches the canonical text) | The same design as pipseek: an externally built database, downloaded and searched offline. But its sync workflow has failed on every run since 2026-11-22 (`gh run list`), its database dates from 2026-10-31, and it isn't on PyPI (the JSON API answered 404) |
| [idea-reality-mcp](https://github.com/mnemox-ai/idea-reality-mcp) | reject | MIT, LICENSE:1-3 at 83281b4 (matches the canonical text) | Produces a "reality score", not raw results and ledger lines; searches PyPI through libraries.io (`src/*/sources/pypi.py:18`), which has shut down; in maintenance mode since 2026-08 |
| [ghx](https://github.com/brunoborges/ghx) | reject (for N4) | MIT, LICENSE:1-3 at 100b2e8 (matches the canonical text) | A Go caching proxy daemon in front of the `gh` CLI. It caches and coalesces repeated read commands across agents (README, docs only) rather than pacing to stated limits or writing results and ledger lines, and it needs a separate install |
| [supersearch](https://github.com/hermes-labs-ai/supersearch) | borrow ideas | Apache-2.0, LICENSE at 71fabeb (matches the canonical text, with a copyright line added above it) | A multi-source search CLI for agents (GitHub, Hacker News, arXiv, the web) whose JSON "receipt" tells failed sources apart from empty results (README, docs only), as the harvester's ledger does. It covers no package registry |

Seen, not classified: [agithub](https://github.com/mozilla/agithub), [aiogithubapi](https://github.com/ludeeus/aiogithubapi), [octokit.py](https://github.com/khornberg/octokit.py), [action0-github-api](https://github.com/LaughInJar/action0-github-api), [pip-search-ex](https://github.com/gitdwarf/pip-search-ex) (an opportunistic cache of PyPI's JSON API, filled one request every 0.15 s), [fossick-mcp](https://github.com/Lipdog/fossick-mcp), [mcp-pypi](https://github.com/kimasplund/mcp-pypi) and [pse](https://github.com/mdonmez/pse) (each matches names in PyPI's Simple index or looks a package up by name in its JSON API, with no keyword search over summaries).

**N4, an existing harvester for software routes:** none found. No tool found paces GitHub and registry searches to their stated limits while writing raw results and ledger lines to disk. ghx and supersearch are the closest, and each covers only part of that. The basis is thin: four GitHub query wordings, three npm queries and the PyPI index search aimed at it.

**PyPI search avenues ruled out:**
- **libraries.io** shut down, its API included, on 2026-11-30. Its users were sent an email announcing it, quoted in [badges/shields#12320](https://github.com/badges/shields/issues/12320), and `https://libraries.io/` now serves Sonar's product page (fetched 2026-12-15).
- **ecosyste.ms** has no free-text package search: the path list of its [OpenAPI file](https://packages.ecosyste.ms/docs/api/v1/openapi.yaml), read whole, offers exact keywords (`/keywords/{keywordName}`), lookups and registry listings only, and `/packages/search` answered 404.
- **[deps.dev](https://deps.dev)**, which libraries.io's shutdown email recommends, has no search: every endpoint in its [v3 API reference](https://docs.deps.dev/api/v3/), fetched whole with `curl`, looks up a package, version, project, advisory or file hash by key.
- **PyPI's Simple index** gives names only.
- **PyPI's BigQuery dataset** needs a Google Cloud account.
- **[pypi-json-data](https://github.com/pypi-data/pypi-json-data)** answered 404, as did its organization, on 2026-12-15. Search results still list it, so this isn't proof it is gone.

## Coverage ledger

| Route | State | Queries or reason |
|---|---|---|
| The stack itself | searched | `harvest.py`'s dependency (the paper-search-mcp fork) and its `http_limits` session factory |
| Earlier notes and decisions | searched | [harvest pipeline note](2026-11-07-search-harvest-pipeline.md); the LLD's Open Questions on more scripts |
| GitHub repository search | searched | `github api client language:python`; `github rest api typed client`; `pypi package search cli` (which found pipseek); `prior art search github npm pypi agent` (no hits); `github search cli`; `search harvester json`; snowball from pipseek: `pip search replacement`. Each in both sorts |
| GitHub topics | searched | Topic lookups for `github-api` (variants `github-rest-api`, `github-search-api` and others), `pypi-search`, `pip-search` and `pipseek`; `topic:github-api language:python`, `topic:pypi-search` and `topic:pip-search`, each in both sorts (no new candidate) |
| GitHub code search | searched | `repo:<lead> pypi.org` for the three snowball leads, to find how each searches PyPI |
| PyPI | searched | Through the pipseek index, over summaries and keywords: "github" with "api client", "rest client" or "sdk" (148 rows, 1 of the 4 clients; `raw/pypi-index-q1.txt`); "github" with "api" (677 rows, 3 of the 4, not GitHubKit; `raw/pypi-index-q2.txt`), the two together finding all four; summaries matching "pypi" and "search". JSON API lookups of github3.py, PyGithub, githubkit, ghapi, sprat, fossick-mcp, mcp-pypi and pse |
| npm | searched | `github search repositories rate limit`; `pypi search`; `registry search npm pypi crates` (nothing relevant) |
| ecosyste.ms | searched | API path listing; `/packages/search?q=github client` (404) |
| libraries.io | excluded | Shut down on 2026-11-30 (see above) |
| Hosted services | searched | deps.dev's v3 API reference, read whole (see above) |
| LibHunt | excluded | Quick pass; the clients the developer named were found directly by the topic search |
| General web search | searched | `libraries.io Sonar acquisition API shut down 2026`; `PyPI keyword search API alternative since XML-RPC search disabled`; `PyPI metadata dataset sqlite download all package summaries` |
| crates.io | excluded | Quick pass; the harvester reaches it through its documented API and sparse index, and no client is needed |
| GitLab search, Codeberg search | excluded | Quick pass; Codeberg also blocks scripted clients |
| Awesome lists | excluded | Quick pass |

Snowball: round 2 followed pipseek (other pip-search replacements, and the tools the PyPI index surfaced) and found no new serious candidate.

**Refresh trigger** for the choice of pipseek's index: look for another avenue when its `index` release goes more than a week without an update, when the repo is archived, when the index format's version line (`#pipseek-index v1`) changes, or when the file gains a stated license.

Could not verify: whether [pypi-json-data](https://github.com/pypi-data/pypi-json-data) is gone or was moved (404 on 2026-12-15).
