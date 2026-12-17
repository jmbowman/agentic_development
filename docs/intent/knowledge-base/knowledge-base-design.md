---
parent: high-level-design
prefix: KB
---

# Knowledge base

## Problem

Agents write most of a project's documentation: designs, specs, decisions, prior-art notes, guides and logs. Each page is written for a purpose, then read later by a person reviewing the work or by an agent picking it up. As Markdown files in a repo, the pages are hard to browse: a person opens them one by one, GitHub's search is weak, and nothing shows what a page connects to or which pages nobody reaches. An agent fares better, since it greps the files, but it has no short summary of a page to read before deciding whether to read the whole of it.

## Approach

Every project made from a template keeps its knowledge base in `docs/`, as plain Markdown with YAML frontmatter and relative `.md` links, and builds it into a static site:
- **Bundle pages** carry an Open Knowledge Format (OKF) `type` and a one-line `description` in their frontmatter, so both readers can tell what a page is and what it says before reading it. `docs/` is an OKF bundle, which OKF tools can read as it stands ([pages](pages/pages-design.md)).
- **The site** is an mdBook book over `docs/`, with Pagefind as its search and Mermaid diagrams rendered, built and checked in CI and served locally with live reload ([site](site/site-design.md)).
- **Wayfinding** comes from one mdBook preprocessor, `mdbook-wayfinding`, which reads the links written in page bodies and each page's frontmatter, and adds to each page the views that help a reader find the next page: the links in and out of it grouped by kind, a Related list that says why each entry is there, and the page's frontmatter; and to the site a docs-health page for the people who maintain it ([wayfinding](wayfinding/wayfinding-design.md)).

People read the site. Agents read the Markdown: they grep `docs/`, and read `description` fields before opening whole pages. Both read the same files, so nothing is written twice. The backlog stays in `backlog/`, outside the bundle; its task pages and board reach the site as pages generated when the site is built, by a separate view preprocessor (AD-326).

This sub-HLD holds what the three leaves share: the vocabulary, the build pipeline and the order of its steps, and where each piece lives. It owns no specs; its leaves do.

## Vocabulary

- **Bundle:** `docs/`, the folder of knowledge-base pages, read as an OKF bundle. `backlog/` is outside it.
- **Page:** a chapter of the built site: a bundle page that the book lists in `SUMMARY.md`, or a page a preprocessor generates during the build.
- **Bundle page:** a Markdown file in the bundle, listed in `SUMMARY.md` or not, other than the book's own `docs/SUMMARY.md` and the files in a data folder (a folder of machine-written records); a data folder's `README.md` is a bundle page ([pages](pages/pages-design.md)).
- **Kind:** what a page is, as its `type` frontmatter value names it (`design`, `spec`, `decision-record` and so on; [pages](pages/pages-design.md) lists them). Kinds are named for the questions readers bring to a page, and the site groups and draws pages by kind.
- **Body link:** a relative link to another page, written in a page's body. Links in `SUMMARY.md` (the sidebar) and links the preprocessor itself adds aren't body links.
- **Wayfinding views:** what `mdbook-wayfinding` adds to the site: the per-page link lists, the neighbourhood drawing, the Related list, the frontmatter ribbon, the search filters and hover previews, and the docs-health page.

## Target Users

- A developer reviewing what agents wrote, who browses and searches the site rather than opening files.
- An agent picking up work, which greps `docs/` and reads descriptions to choose what to open.
- A maintainer of the knowledge base (person or agent) checking for orphaned, unreachable or overdue pages.
- Projects outside this system: `mdbook-wayfinding` is a general mdBook preprocessor, configured by `book.toml`, with nothing specific to this system's page kinds.

## Goals

- A project made from the template builds its site with one command, and its CI fails on a bundle page whose frontmatter doesn't parse, lacks a `type` or `description`, or holds a Mermaid diagram that doesn't parse.
- A reader on any page sees what links to it and what it links to, grouped by kind, and a Related list whose entries each say why they are listed, without a client-side graph library.
- A maintainer finds orphaned pages, dead ends, unreachable pages and pages past their review date on one page of the site.
- The site rebuilds in about a second for a few hundred pages, so it can be rebuilt after every batch of edits.

## Non-Goals

- A whole-site graph drawing. The evidence found for one is weak ([the graph-views note](../../prior-art/2026-12-09-useful-docs-site-graph-views.md#verdict), item 6); the sidebar stays the site's overview.
- Ordering navigation by link structure. `SUMMARY.md` stays hand-curated.
- Search for agents through the site. Agents search the Markdown; Pagefind's index is built for the browser.
- OKF's `index.md` listings, `log.md` and `okf_version`, which wait until the spec settles.
- Hosted search (Meilisearch and the like), until Pagefind's results miss on typos or wording in real use.

## Tenets

The HLD's tenets apply. Two more lean this subtree's choices:

1. **Every view answers a question a reader brings.** A view that only looks informative (a whole-site graph, a centrality ranking) isn't built; a list that answers "what links here?" or "which pages does nobody reach?" is.
2. **A list beside every drawing.** Whatever is drawn is also given as text a keyboard and a screen reader reach, and nothing is told by colour alone.

## System Design

### Build pipeline

mdBook runs its preprocessors in an order set by each one's `before` and `after` keys, then its outputs in name order. The knowledge base's book runs:

```mermaid
flowchart TB
  SRC["docs/ pages and SUMMARY.md"] --> VIEW["view preprocessor:<br/>generated views, task pages"]
  VIEW --> LINKS["mdBook links:<br/>expands includes"]
  LINKS --> WAY["mdbook-wayfinding"]
  WAY --> MER["mdbook-mermaid"]
  MER --> HTML["html output"]
  HTML --> PF["pagefind output:<br/>search index"]
```

The view preprocessor runs first, so the links in the pages it generates are body links to the wayfinding views. mdBook's `links` preprocessor runs before `mdbook-wayfinding`, so links in included text count as body links of the page that includes them. Pagefind indexes the rendered HTML, so it runs as an output after `html`, on every build and every `mdbook serve` rebuild.

### Leaves

| Leaf | Prefix | Owns |
|---|---|---|
| [pages](pages/pages-design.md) | `KB-PAGE` | The bundle's frontmatter: the required `type` and `description`, the optional review keys, the kinds, how existing pages and the pages skills write gain them, and the diagram guidance for authors |
| [site](site/site-design.md) | `KB-SITE` | The book's configuration: preprocessor and output order, Pagefind and its styling, Mermaid rendering and its CI check, sub-path hosting, and how each tool is pinned and installed in a project |
| [wayfinding](wayfinding/wayfinding-design.md) | `KB-WAY` | `mdbook-wayfinding`: its configuration, the link graph it reads, and each view it writes |

### Where the pieces live

| Piece | Lives in |
|---|---|
| This design and its leaves | this repo, `docs/intent/knowledge-base/` |
| `mdbook-wayfinding` | its own repository, released with its own tags and prebuilt binaries; general-purpose, so its release doesn't follow this repo's |
| The view preprocessor | designed by AD-326 and built by AD-504 |
| A project's book (`book.toml`, theme files, `SUMMARY.md`) and its `docs` build, serve and check tasks | rendered by each template; copier-python first |
| The authoring rules that state the kinds and the diagram guidance for agents | the rules file AD-258 writes |

A spec lives in the repo whose tests are its evidence. The wayfinding leaf's design and specs move to `mdbook-wayfinding`'s repository when its build starts there (AD-453); the site leaf's, with KB-PAGE-012 (the template's starting pages), move into copier-python's design tree, under that repo's own ID conventions, when the template wiring starts there; and KB-PAGE-009, KB-PAGE-023 and KB-PAGE-024 move with the view preprocessor's design if that tool is built outside this repo (AD-326). Until a leaf moves, its specs stay here, unmarked (`[ ]`), as the input its build reads, each cited by the task that carries it. Once it moves, the table above links to its new home, and the leaf is removed from this repo.

## Key Design Decisions

- **mdBook with Pagefind and one custom preprocessor.** mdBook is maintained, in mise's registry and resolves relative `.md` links natively; Pagefind (BM25 ranking, stemming, per-heading results, filters, a chunked static index) replaces its search. Spikes confirmed both, with custom code of 257 lines of Rust and 145 of JavaScript for backlinks, graph data and filters ([the docs-site note](../../prior-art/2026-10-23-docs-site-search-and-graph-features.md#verdict)). This design moves code from JavaScript to Rust (the JavaScript shrinks to the preview script) and grows the Rust by the health page, the SVG drawing, the Related scorer with its text signal, the ribbon, configuration checks, README link repair and the `install` command ([the graph-views note](../../prior-art/2026-12-09-useful-docs-site-graph-views.md#verdict)), so whether the custom code stays within the size below is checked against the built code (AD-453). *Alternative:* ProperDocs with MaterialX and MkDocs plugins, which covers every view with no custom code, on a base that is fracturing (MkDocs unmaintained, Material in maintenance mode, MaterialX with one maintainer). Re-ranked if the custom code outgrows a small preprocessor and a few hundred lines of JavaScript.
- **Views built at build time, in Rust.** The views are laid out and written by the preprocessor, as HTML and SVG, so pages need no graph library, and the whole site can be rebuilt often without a slow build. The preprocessor reuses mdBook's own Markdown parser (`mdbook-markdown`), so it sees the same links mdBook renders, and parses frontmatter as OKF requires (YAML 1.2, core schema). *Alternatives:* a client-side graph (D3), which the spike built and the views no longer need; a preprocessor in another language, which would need its own Markdown parser.
- **The preprocessor draws the frontmatter ribbon.** It already parses every page's frontmatter, so it writes the ribbon at the end of the page itself. *Alternative:* mdbook-frontmatter-render, which places the ribbon after the first heading (moving it needs a theme and CSS override) and publishes no release binaries, so every project would build it from source.
- **`docs/` is the OKF bundle; the backlog stays outside it.** OKF tools pointed at `docs/` see only knowledge-base pages, and mdBook can't serve a chapter outside its source folder, so task pages are generated into the book rather than linked from `backlog/`. *Alternatives:* moving `backlog/` under `docs/` (task files would join the bundle, and their `type` is Backlog.md's task category); a second site for the backlog (two searches).
- **`mdbook-wayfinding` in a repository of its own.** It serves any mdBook site, and its releases (prebuilt binaries for each platform) follow its own changes, not this repo's tags. *Alternatives:* a crate in this repo, released by this repo's tags (a binary release in a repo that otherwise releases by reference); crates.io only, installed with `cargo install` (every project would need a Rust toolchain or a cache).
- **Specs live where their tests run.** This repo's `lid` check (lidc's coverage check, failing on warnings) fails a spec marked `[x]` that no test in this repo cites, so a spec whose evidence is another repo's tests could never be marked here; copier-python already keeps the specs for what its template renders in its own design tree. *Alternatives:* keeping the specs here with a pointer to the other repo's evidence and an exclusion from the coverage check, which lidc doesn't offer; tests here against this repo's own book, which duplicate the template's tests and bind this repo, which isn't a template consumer, to the template's specs.

## References

- [The docs-site note](../../prior-art/2026-10-23-docs-site-search-and-graph-features.md): the generator, search and preprocessor choice.
- [The graph-views note](../../prior-art/2026-12-09-useful-docs-site-graph-views.md): which views to build, and the OKF reading.
- [The progressive-disclosure note](../../prior-art/2026-10-23-progressive-disclosure-knowledge-base.md): authoring rules, linters and page conventions.
- [The related-pages note](../../prior-art/2026-12-14-related-pages-text-similarity.md): the route for the Related section's text signal.
- [The generated-views note](../../prior-art/2026-11-19-generated-views-over-markdown.md): the view preprocessor.
- [mdBook with Pagefind](../../wiki/mdbook-pagefind.md) and [the graph preprocessor spike](../../wiki/mdbook-graph-preprocessor.md): the setups that worked and their caveats.
- [Open Knowledge Format v0.3](https://github.com/open-knowledge-format/open-knowledge-format).
