# Prior art: PyPI and cross-ecosystem package search routes for the prior-art skill (2026-12-17)

- **Effort:** quick pass, because the developer chose it. A route in `sources.md` is a two-way door: one table row, replaced as easily as it was added.
- **Already known:** asked; unanswered. The developer knew the route would need a Google Cloud account and ruled it acceptable through the BigQuery sandbox only (AD-98). [pypinfo](https://github.com/ofek/pypinfo) was known as a BigQuery wrapper for download counts, not metadata.
- **Common uses,** proposed at intake and not corrected:
  1. An agent running a prior-art search finds PyPI packages by keywords drawn from a need. This is the main use.
  2. It narrows the results by classifier or by recent upload.
  3. It finds the packages that depend on a given package.

  Looking up a package by a known name is left out: PyPI's JSON API already serves it.
- **Related:** [the catalogs note](2026-11-04-agent-readable-catalogs-and-paper-sources.md) chose the skill's routes, libraries.io among them. libraries.io has since been withdrawn: its site redirects to Sonar, and its API answered 403 on 2026-12-09 (AD-459). [librariesio/libraries.io#3625](https://github.com/librariesio/libraries.io/issues/3625) reported the same 403s and redirect in late November, and its update of 2026-12-01 said the API answered again. This note supersedes nothing.

## Need and criteria

| Requirement | Underlying need |
|---|---|
| Keyword search over PyPI that a script may run | PyPI's own search page blocks scripted clients, and libraries.io, the skill's scriptable stand-in, is gone |
| Name, summary and keywords of every PyPI project | A need's vocabulary is matched where packages describe themselves |
| Optionally upload dates, classifiers and dependencies | Common uses 2 and 3 |

**Hard criteria:**
- **H1:** scriptable within the service's terms: no bot challenge worked around, and `robots.txt` or the service's docs allow the use.
- **H2:** covers all of PyPI, refreshed at least weekly.
- **H3:** costs nothing: free, or within the BigQuery sandbox's 1 TiB of queries a month (no billing account).

**Preferences:** no account; daily refresh; the extra filters of uses 2 and 3; more than one ecosystem.

## Verdict

**Unaudited (quick pass by developer choice).** Three routes meet every hard criterion and serve different uses, so the quick pass's switch-up condition holds. The developer chose to finish as a quick pass and ruled on the routes:
- **[pipseek](https://github.com/ohmybahgosh/pipseek)'s published index** is the PyPI keyword route (use 1). It is a 38 MB file that needs no account and can be searched as freely and as often as needed.
- **PyPI's BigQuery table** (`bigquery-public-data.pypi.distribution_metadata`) is the route for uses 2 and 3, and for occasional searches of README text.
- **The cross-ecosystem route** that replaces libraries.io is left to AD-521. [deps.dev](https://docs.deps.dev/bigquery/v1/)'s BigQuery dataset and [patent](https://github.com/r14dd/patent) are its candidates.

## Measurements

Each query was dry-run first (free, no data read), and each real query carried a `maximumBytesBilled` cap. The whole run billed about 41 GB of the sandbox's 1 TiB. Request and response files are in `tmp/ad-99/` in the slice's worktree.

**`bigquery-public-data.pypi.distribution_metadata`** (table metadata through the BigQuery REST API, 2026-12-17): 199.2 GB logical, 27,258,560 rows (one per uploaded file), partitioned by month on `upload_time`, not clustered. Its 39 columns include `name`, `version`, `summary`, `description`, `keywords`, `classifiers`, `requires_dist`, `project_urls`, `license_expression` and `upload_time`.

| Query shape | Scanned (dry run) | Within the free 1 TiB a month |
|---|---|---|
| Regex over name, summary and keywords, all time | 2.72 GB | about 400 |
| The same, uploads in the last 730 days | 1.52 GB | about 720 |
| The same, one row per project showing its latest matching release (`GROUP BY name`) | 2.93 GB | about 370 |
| Adding `classifiers` | 10.03 GB | about 110 |
| `requires_dist` naming a given package | 6.78 GB | about 160 |
| Regex over `description` (READMEs), all time | 159.48 GB | about 7 |
| The same, last 730 days | 97.01 GB | about 11 |

A real search, `backlog` together with `markdown`, `md` or `task` in name, summary or keywords, matched against every release and shown as one row per project with its latest matching release, returned 22 projects and billed 3.17 GB. 21 of them were relevant to the words searched: Markdown backlogs, agent task trackers and Backlog.md ports. The other, `dewey`, is a Postgres task queue. A search of each project's latest release only would need a different query (for example a `QUALIFY` on each name's latest upload), whose scan size wasn't measured.

**pipseek's index** (`pypi-index.tsv.gz` on the repo's `index` release, the copy of 2026-12-16, SHA-256 checked against the published `.sha256`): 37,972,339 bytes compressed and 968,643 projects, one per line, with columns name, change serial, summary and keywords. A GitHub Actions workflow rebuilds it daily from PyPI's Simple and JSON APIs, fetching only the projects that changed (`.github/workflows/index.yml` at dfd40cc). The data sources are from its README, *docs only*. The same `backlog` search with `awk` over the file found 21 of BigQuery's 22 projects and none that BigQuery missed. The one it missed, `dewey`, matched in BigQuery only through an older release's summary: the index keeps each project's latest metadata only.

**`bigquery-public-data.deps_dev_v1.PackageVersions`** (the dataset's table list through the BigQuery REST API, 2026-12-17): partitioned by day on `SnapshotAt` and clustered on `System` and `Name`; its size and row count weren't recorded. Its `Description` column holds each version's description as text, HTML or Markdown (deps.dev's docs). The data deps.dev generates (resolved dependencies, advisory statistics and the like) is CC BY 4.0. Package data aggregated from the registries, descriptions included, comes under each source's own terms ([deps.dev BigQuery docs](https://docs.deps.dev/bigquery/v1/)).

| Query shape | Scanned |
|---|---|
| Description regex through the `PackageVersionsLatest` view | 1,740.20 GB (dry run), more than a month's free tier |
| The same on the base table, `DATE(SnapshotAt) = '2026-12-14'` (the latest snapshot) | 18.95 GB (dry run and billed) |
| The same, `System = 'NPM'` only | 8.75 GB (dry run) |
| An exact `SnapshotAt` timestamp without its fractional seconds | 0 GB: it matches no partition, and so no rows |

On the snapshot of 2026-12-14, the same `backlog` search (with `markdown` or `agent`), by ecosystem:

| System | Packages | Versions with a description | Projects matched |
|---|---|---|---|
| Cargo | 409,434 | 4,063,571 of 4,063,589 | 5 |
| Go | 2,515,734 | 0 of 49,542,941 | 0 |
| Maven | 972,540 | 22,862,247 of 23,625,673 | 1 |
| npm | 14,226,060 | 78,592,358 of 90,052,232 | 217 |
| NuGet | 899,768 | 16,834,835 of 16,834,868 | 9 |
| PyPI | 932,055 | 9,938,947 of 10,615,321 | 14 |
| RubyGems | 198,966 | 1,789,426 of 1,789,426 | 3 |

deps.dev's PyPI descriptions matched 14 projects and PyPI's own table 22, but the two searches aren't comparable: they used different terms (`agent` in place of `md` or `task`) and different columns (deps.dev's `Description` against PyPI's name, summary and keywords). The 14 PyPI names weren't recorded, because the saved deps.dev result stops at its 200-row limit inside npm.

## Candidates

Licenses marked "exact match" were read whole and compared with the canonical text from `gh api licenses/<id>`, whitespace ignored.

| Candidate | Class | License (file at commit) | Reason |
|---|---|---|---|
| [pipseek](https://github.com/ohmybahgosh/pipseek)'s index | adopt | GPL-3.0 (`LICENSE` at dfd40cc, exact match) for the code; the index file states no license of its own | Every PyPI project's name, summary and keywords in one file rebuilt daily, with no account or key: a `zgrep` or `awk` over it is the keyword search. It has one maintainer and the repo dates from 2025-02-04; when the file goes stale or away, PyPI's BigQuery table covers the same columns |
| [PyPI's BigQuery table](https://docs.pypi.org/api/bigquery/) | adopt, for uses 2 and 3 | CC BY 4.0 (PyPI's BigQuery page: "The tables and its pertaining data are licensed under the Creative Commons License", linking CC BY 4.0) | Covers every release since PyPI began, with classifiers, dependencies and README text; 2.7 GB for a keyword search, 159 GB for a README search. Needs a Google Cloud project in the sandbox and an interactive sign-in, so cloud sessions and machines without an account can't use it |
| [deps.dev](https://docs.deps.dev/bigquery/v1/)'s BigQuery dataset | adopt, provisionally; the route's role is AD-521's | CC BY 4.0 for its generated data; descriptions and other registry data under each registry's own terms (its docs) | Every description in six ecosystems, matched exhaustively and filterable by SQL, at 19 GB a search; Go has no descriptions |
| [patent](https://github.com/r14dd/patent) | borrow ideas; whether to adopt it as a tool is AD-521's | MIT OR Apache-2.0 (`LICENSE-MIT` exact match apart from the holder line; `LICENSE-APACHE` exact match; at 4116aad) | A Rust CLI that fans one query out to 19 sources, takes the top 15 to 50 results from each (for example `src/sources/npm.rs:95`, `src/sources/crates_io.rs:69`) and ranks them by embedding similarity alone, ignoring age and popularity because an abandoned tool is still prior art (`src/rank.rs`). Its PyPI source scrapes the bot-walled search page and reports itself unreachable (`src/sources/pypi.rs:1-11`). Nine of its sources aren't in `sources.md`: Artifact Hub, Docker Hub, Hackage, Hex, JetBrains plugins, Maven Central's search, Packagist, the VS Code Marketplace and Hacker News through Algolia |
| [pypx](https://github.com/mattstrayer/pypx) | reject | MIT (GitHub's detection; not read) | Its agent-facing `pypx.app/api/search.txt` matches names only in practice: it fills in summaries for the top 50 packages by downloads (`api/internal/worker/background.go:224-230` at 956e640), and a `backlog` search returned 34 name matches, none with a summary. Its per-package `.txt` briefings are outside this need |
| [pip-search-ex](https://github.com/gitdwarf/pip-search-ex) | reject | MIT (GitHub's detection; not read) | Downloads PyPI's name list and fills in summaries one JSON request at a time as it is used (README); pipseek's prebuilt index is the finished form of the same idea |
| [depcart](https://github.com/Djain912/depcart) | reject | MIT (GitHub's detection; not read) | A VS Code extension whose PyPI search matches names against PyPI's name list (`src/registries/pypi.ts` at 219c6de), falling back to ecosyste.ms |
| [pypi-web](https://github.com/strayge/pypi-web) | reject | none: the repo has no license file | Loads PyPI metadata from BigQuery with a service-account key; last pushed 2023-06-15, and nothing beyond querying the table directly |
| [pypi_explorer](https://github.com/gutfeeling/pypi_explorer) | reject | none: GitHub detects no license | A 1 GB SQLite dump, last pushed 2016-12-25 |

Seen, not classified:
- [pypinfo](https://github.com/ofek/pypinfo), which covers download counts;
- [dist-meta](https://github.com/repo-helper/dist-meta), a metadata parser;
- [pypi-map](https://github.com/lennart-finke/pypi-map);
- [djangopackages](https://github.com/djangopackages/djangopackages)' discovery probes over the same table, whose issue #1810 measured 9.05 GB for a whole-index classifiers query;
- [Repology's PyPI cache](https://pypicache.repology.org/), which covers recently changed projects only, as a web search summary described it (the page itself wasn't read);
- pypi-data/pypi-json-data, which a web result named; its repo answered 404 on 2026-12-17.

## Coverage ledger

| Route | State | Queries or reason |
|---|---|---|
| The repo's notes and decisions (step 0) | searched | `grep -i` for `libraries.io`, `bigquery` and `pypi` over `docs/` and `backlog/` |
| BigQuery public datasets (the native audit) | searched | `pypi.distribution_metadata` and `deps_dev_v1` table metadata; 13 dry runs, one of which BigQuery rejected for a column name that doesn't exist; 4 capped real queries (two keyword searches, deps.dev's latest snapshot time, and a per-ecosystem count) |
| GitHub repository search | searched | `pypi bigquery metadata search`, `pypi distribution_metadata`, `pypi package search bigquery`, `topic:pypi topic:bigquery`, each by stars and pushed in the last 12 months by update time; `topic:pypi-search` and `topic:package-search` by stars. The topics were chosen from the need, not looked up with GitHub's topic search |
| GitHub code search | searched | `"pypi.distribution_metadata" summary`; `"pypi.distribution_metadata" keywords` |
| General web search | searched | `bigquery-public-data.pypi.distribution_metadata table size GB query bytes processed`; `download full PyPI package index names summaries keywords full-text search offline dump`; `deps.dev BigQuery PackageVersions Description keyword search packages across ecosystems` |
| PyPI | excluded | The need is a route to PyPI itself; its data was searched through BigQuery and pipseek's index |
| npm, crates.io and the other registries | excluded | Quick pass |
| libraries.io | excluded | Withdrawn: its site redirects to Sonar, and its API answered 403 on 2026-12-09 (see Related) |
| ecosyste.ms | excluded | Exact-keyword lookup only, with no free-text search (`sources.md`) |
| Literature routes | excluded | No approach question |

There were two snowball rounds. The second, seeded by pipseek, deps.dev and patent (from their releases, their tables, and pages listing PyPI dumps), added no serious candidate.

Could not verify:
- the GitHub topic variants, which weren't looked up with topic search;
- the licenses of the rejected candidates, which were taken from GitHub's detection.
