---
parent: knowledge-base
prefix: KB-SITE
---

# Knowledge-base site

## Context and Design Philosophy

The site is how a person reads the knowledge base: a static mdBook book over `docs/`, with search, diagrams and the wayfinding views, that builds in about a second for a few hundred pages, so it can be rebuilt after every batch of edits and checked on every CI run. Each template renders the book's configuration into its projects; this leaf sets what that configuration does, so every project's site behaves the same.

The site adds to the Markdown and never rewrites it. Pages keep standard relative `.md` links and YAML frontmatter, which read the same on GitHub, in an editor and to an agent.

## The book

- **Source folder:** `docs/`. Its `SUMMARY.md` is hand-curated and lists every bundle page ([pages](../pages/pages-design.md)); mdbook-lint's MDBOOK005 check flags a bundle page missing from it (Checks, below). The book sets `create-missing = false`, so an entry in `SUMMARY.md` with no file fails the build rather than creating an empty page.
- **First chapter:** `docs/README.md`, an `overview` page that mdBook renders as the site's `index.html`, so no second copy of the first chapter is written. Every folder's landing page is a `README.md`, which GitHub also shows for the folder; `mdbook-wayfinding` repairs mdBook's links to every `README.md` page. No page is named `index.md` or `log.md`, which OKF reserves for its listing and log formats.
- **Hosting:** the book sets `site-url` to the path it is served under (`/<repo>/` for a GitHub Pages project site), so the 404 page, which GitHub Pages serves at any missing path, loads its styles, scripts and search from the right place. `mdbook serve` overrides it for local preview.
- **Location of the configuration:** each template places `book.toml` and the theme folder where its own conventions put config (copier-python's `.config/copier-python/`), with the source folder pointing at `docs/`. The build folder is gitignored, as are the plugin assets the build and serve tasks install (below).
- **Plugin assets.** The build, serve and `check` tasks run `mdbook-wayfinding install` and `mdbook-mermaid install` before mdBook, so the scripts and styles each plugin needs are written from the pinned binary on every build and never drift from it. The tracked `book.toml` already lists those files, so the install steps change no tracked file.
- **Data folders.** A project names the folders under `docs/` that hold machine-written records ([pages](../pages/pages-design.md)); the `SUMMARY.md` check leaves their files out, except each folder's `README.md`, which shows the records through a generated view. mdBook copies no `.md` file that isn't a chapter into the build, so a page's link to a record file would break on the site; the view preprocessor rewrites each such link in the built book to the record's anchor in its folder's view, and the Markdown keeps the link to the file. This repo's data folder is `docs/review-log/`.
- **Docs-health page.** Among its starting pages, the template renders a `reference` page that holds `mdbook-wayfinding`'s health marker ([wayfinding](../wayfinding/wayfinding-design.md)), listed in `SUMMARY.md`, so every project's site has a health page from its first build.
- **Generated pages.** The book sets `mdbook-wayfinding`'s `health-exclude` and `related-exclude` to the task pages and board the view preprocessor generates, so the backlog doesn't fill the health page's lists or other pages' Related lists, while each task page still lists its own links.

## Preprocessors and outputs

| Step | Runs | Ordered by | Does |
|---|---|---|---|
| view preprocessor | first | `before = ["index", "links"]` | Replaces view markers and generates the task pages, each with its title (AD-326) |
| `index` (mdBook's) | after the view preprocessor | built in | Renames each `README.md` chapter's path to `index.md` |
| `links` (mdBook's) | after `index` | built in | Expands `{{#include}}` and the like |
| `mdbook-wayfinding` | after `links` | `[preprocessor.wayfinding]`, `after = ["links"]` | Writes the wayfinding views ([wayfinding](../wayfinding/wayfinding-design.md)) |
| `mdbook-mermaid` | after `mdbook-wayfinding` | `[preprocessor.mermaid]`, `after = ["wayfinding"]` | Turns `mermaid` code blocks into diagrams |
| `html` output | first output | outputs run in name order | Renders the site, with mdBook's own search disabled |
| `pagefind` output | after `html` | name order (`html` < `pagefind`) | Indexes the rendered HTML |

No step is optional: a missing or failing tool fails the build, so a site never ships without its search or its diagrams. Running `mdbook-wayfinding` after `links` lets links in included text count as links of the page that includes them. Running Pagefind as an output, rather than as a step after `mdbook build`, keeps the index current in every `mdbook serve` rebuild: the HTML output empties its folder on each build, and outputs run before the browser reloads.

## Search

Pagefind replaces mdBook's search: `[output.html.search] enable = false`, and the theme's `index.hbs` loads Pagefind's Component UI, puts its trigger where mdBook's search button was (with the same `/` shortcut), gives each result the chapter's title from `SUMMARY.md`, and sets Pagefind's base URL and bundle path from the page's root so results resolve under a sub-path. The indexed content is each chapter's `<main>`, leaving out the print page and the 404 page; the wayfinding views mark themselves `data-pagefind-ignore`, so link lists and the ribbon don't match searches for the pages they name.

**Filters.** Pagefind's filters come from the `data-pagefind-filter` markup `mdbook-wayfinding` writes for the frontmatter keys the book names (`type` and `tags`), so a reader can narrow results to one kind.

**Styling.** The search trigger and results follow mdBook's theme: Pagefind's colour variables are mapped onto mdBook's for all five of its themes, the trigger is styled as one of the menu bar's icon buttons, and results use mdBook's fonts and link colours. The theme's additions live in one stylesheet the book lists in `additional-css`.

[mdBook with Pagefind](../../../wiki/mdbook-pagefind.md) records the setup that worked and its caveats.

## Diagrams

`mdbook-mermaid` renders `mermaid` code blocks on the site; GitHub renders the same blocks natively. Neither fails on a diagram that doesn't parse, so the project's `check` task runs `merman`'s lint over every `mermaid` block in `docs/`, and fails on any that doesn't parse. A diagram that the lint rejects but the renderers draw, which can happen while `merman` lags Mermaid, is a named exception (HLD tenet 4): the block carries a Mermaid comment line `%% lint-exception: <reason>`, which both renderers ignore and which moves with the block when the file changes. The `check` task's output lists each block it skipped, and reports one that now parses as an exception no longer needed (KB-SITE-012, KB-SITE-027), so an exception stays visible until `merman` catches up and is removed once it does. The lint runs in `check`, so in CI; whether it is fast enough for the commit hook (HLD tenet 5) is measured by the template's wiring.

## Checks

The project's `check` task builds the site, as CI runs it, and fails when:
- a page's frontmatter doesn't parse, which fails every build, `mdbook serve`'s included, since the page can't be shown correctly;
- a bundle page lacks a `type` or a `description`, or has a `type` that isn't one of the kinds ([pages](../pages/pages-design.md)), which `mdbook-wayfinding` reports as an error in the check build and as a warning in every other build, so a page being drafted still previews;
- a `mermaid` block doesn't parse;
- a bundle page is missing from `SUMMARY.md`, or an entry names no file;
- a data folder the project names has no `README.md`;
- running the plugins' install steps changed a tracked file, which means the tracked `book.toml` no longer lists what the pinned plugins install.

The site is built through these tasks, which run the install steps; `mdbook build` or `mdbook serve` run directly on a fresh clone lacks the plugins' assets.

mdbook-lint runs with MDBOOK005 and its other `MDBOOK` rules on, and its general Markdown rules off, since the project's Markdown linter already covers those. MDBOOK005 reports a page missing from `SUMMARY.md` as a warning and by default skips every file named `README.md`, so the configuration makes warnings fail the run (`fail-on-warnings`), sets MDBOOK005's `exclude_readme = false` so each folder's `README.md` landing page is checked, and names each data folder in MDBOOK005's `ignore_patterns` by globs that match its record files and leave its `README.md` in. MDBOOK005 also always skips files named `CONTRIBUTING.md`, `LICENSE.md`, `CHANGELOG.md` and `SUMMARY.md`, in any folder and any letter case, whatever its configuration. The check can't see a page missing from `SUMMARY.md` under one of those names, so no bundle page takes one (KB-PAGE-021), and none takes OKF's reserved `index.md` or `log.md` (KB-PAGE-016): rules the authoring rules file states, which no check enforces. A publishing job deploys the check build's own output from a run whose `check` passed, built with `SOURCE_DATE_EPOCH` unset, so the published health page is judged when it was built. A project that takes the site through a template update fails its check until its pages carry the required keys, so the update's pull request includes the project's backfill, as a LID version bump's does its `/update-lid` run. A Renovate update that brings a tool its plugins don't support fails the check build, so it doesn't merge until fixed forward (HLD tenet 6).

## Tools and installation

Every tool is pinned in the project's mise config, installed from a prebuilt binary, and updated by Renovate's mise manager. The site is supported on the platforms every tool ships binaries for: Linux and macOS on x86_64 and arm64, and Windows on x86_64. The view preprocessor is pinned and installed as its own design (AD-326) says, by the same rule.

| Tool | Installed through | Licence |
|---|---|---|
| mdBook | mise's registry (`aqua:rust-lang/mdBook`) | MPL-2.0 |
| Pagefind | `github:Pagefind/pagefind`, its static release binary | MIT |
| `mdbook-wayfinding` | `github:` its repository's release binaries | its repository's |
| `mdbook-mermaid` | `github:badboy/mdbook-mermaid` release binaries | MPL-2.0 |
| `merman` | `github:Latias94/merman` release binaries (`merman-cli-*`) | MIT OR Apache-2.0 |
| mdbook-lint | `github:joshrotenberg/mdbook-lint` release binaries | MIT OR Apache-2.0 |

No tool is built from source in a project, so a project needs no Rust toolchain for its site.

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Search | Pagefind as a second mdBook output | mdBook's built-in search; a hosted engine (Meilisearch); Pagefind run after `mdbook build` | Pagefind adds ranking, stemming, per-heading results and filters with a static index; a hosted engine needs a server; a step after the build loses the index on every `mdbook serve` rebuild |
| First chapter | `docs/README.md` | `docs/index.md`; a generated intro page | OKF reserves `index.md`; mdBook renders a `README.md` as `index.html` without a duplicate, and `mdbook-wayfinding` repairs links to it |
| Where `mdbook-wayfinding` runs | After mdBook's `links` | Before it, as in the spike | After `links`, a link in included text is a link of the page readers see it on; before it, the link graph is incomplete wherever includes are used |
| Mermaid check | `merman`'s lint in `check` | mermaid-rs-renderer's CLI; mermaid-cli | mermaid-rs-renderer's CLI parses leniently and misses most malformed diagrams; mermaid-cli needs a headless Chromium |
| Missing `type` or `description` | Error in the check build, warning in `mdbook serve` | Error everywhere; a separate linter | A draft must still preview; the preprocessor already reads every page's frontmatter, so a second reader would only risk disagreeing with it |
| Installation | Prebuilt binaries through mise | `cargo install` or mise's `cargo:` backend | Building from source needs a Rust toolchain or a cache in every project and CI run |

## Open Questions & Future Decisions

### Deferred
1. Publishing the site (GitHub Pages from CI) is each template's choice per project, since a private repo's Pages site needs a paid plan.
2. A typo-tolerant or semantic search, if real searches miss on typos or wording.
3. Whether the Mermaid lint is fast enough for the commit hook, measured when the template wires it.

## References

- [mdBook with Pagefind](../../../wiki/mdbook-pagefind.md): the spike setup, theme changes and caveats.
- [The review-burden note](../../../prior-art/2026-10-27-review-and-comprehension-burden.md): Mermaid rendering and the render check.
- [mdBook's preprocessor ordering](https://rust-lang.github.io/mdBook/format/configuration/preprocessors.html).
