# Backlinks, a graph view and hover previews for mdBook

The [docs-site prior-art note](../prior-art/2026-10-23-docs-site-search-and-graph-features.md#verdict) left backlinks, the graph view and hover previews to one custom mdBook preprocessor plus some JavaScript, and said to re-rank against the Python runner-up if that code grows past a small preprocessor and a few hundred lines of JavaScript. This page records a spike (AD-253) that built them, together with the Pagefind filters that [mdBook with Pagefind](mdbook-pagefind.md#filters-need-a-preprocessor) left to the same preprocessor. It gives the design that worked, the code's size and cost, and what to know before building it for real. The real build keeps the preprocessor and the previews but not the whole-site graph page: [the graph-views note](../prior-art/2026-12-09-useful-docs-site-graph-views.md#verdict) settles which views to build instead, and [the wayfinding design](../intent/knowledge-base/wayfinding/wayfinding-design.md) specifies them, along with the frontmatter ribbon, which the preprocessor draws in place of mdbook-frontmatter-render.

Tried on Linux x86_64 on 2026-12-06, with mdBook 0.5.4, Pagefind 1.6.0, mdbook-frontmatter-render 0.1.1, Rust 1.99.1 and D3 7.9.0, in Chromium through Playwright, with the book served under a `/agentic_development/` sub-path as a GitHub Pages project site is. The sample was a copy of this repo's whole `docs/` tree at commit 63cbc37 (126 pages) plus an intro page, the graph page and three made-up knowledge-base pages with `type` and `tags` frontmatter: 131 pages and 205 links between them. A synthetic book of 3000 pages was used for timing. macOS, Windows, arm64 and a real GitHub Pages deploy haven't been tried.

## Results

| Check | Result |
|---|---|
| Backlinks | Each page that other pages link to ends with a *Backlinks* section listing them in book order. All 205 backlinks resolve under the sub-path. Links in code spans and code blocks, links with a scheme, and links that leave the book aren't counted |
| Filters from frontmatter | `type` and `tags` became Pagefind filters (`type`: 2 `concept`, 1 `how-to`), and a `tags` filter narrowed a search. Each item of a YAML list becomes its own filter value. Checked through Pagefind's JavaScript API |
| Graph view | The graph page draws all 131 pages and 205 links with D3's force layout in SVG: drag, zoom, a click opens the page, and hovering a page fades all but it and its neighbours. Its colours follow mdBook's themes (Light and Coal checked); pages are coloured by top-level folder, with a legend |
| Hover previews | Resting the pointer on a link to another page for 300 ms shows the top of that page; a link with an anchor starts at that section. The frontmatter ribbon, filter markup and backlinks are left out, and the popover closes when the pointer leaves |
| `mdbook serve` | A backlink added by an edit showed on the next rebuild, 2 s after the save with `--watcher poll` |
| Run time | The preprocessor takes 0.1 s on the 131-page book, whose whole build, Pagefind included, takes 1.7 s. At 3000 pages it takes 0.43 s and 49 MB, in builds of 23 to 30 s that vary by more from run to run than with it on or off |
| Rust build | A clean release build takes 23 s on 8 cores, for a 2.0 MB binary with 6 direct dependencies. `Cargo.lock` lists 70 packages, the preprocessor included, of which a Linux build compiles 66 |

## Size

| Part | Lines | Notes |
|---|---|---|
| Preprocessor (Rust) | 257 | One file, plus 26 lines of unit tests |
| Graph script | 65 | |
| Preview script | 80 | |
| Styles | 17 | |
| D3 7.9.0 | not counted | Vendored, 280 KB minified, ISC (`LICENSE` in the npm package); loaded only on the graph page |

Lines are non-blank and not comments. The JavaScript totals 145 lines, against the note's threshold of a few hundred. For comparison, [mkdocs-network-graph-plugin](https://github.com/develmusa/mkdocs-network-graph-plugin)'s `graph.js` at commit 79bcdf5 is 401 lines counted the same way (474 in all), with a full-screen modal and a per-page local graph that this spike doesn't have. What the spike left out is listed under [Not built](#not-built-or-not-tried).

## Setup

### book.toml

These lines add to the [mdBook and Pagefind setup](mdbook-pagefind.md#booktoml):

```toml
# Runs first, while each chapter still starts with its frontmatter.
[preprocessor.graph]
command = "mdbook-graph"
before = ["frontmatter"]
renderers = ["html"]
filter-keys = ["type", "tags"]

[output.html]
additional-css = ["theme/pagefind-theme.css", "theme/graph.css"]
additional-js = ["theme/graph.js", "theme/preview.js"]
```

A page that should show the whole graph holds the comment `<!-- graph -->` where the graph goes. D3 goes in the book's source folder as `vendor/d3.min.js`, beside the Markdown, with the npm package's `LICENSE` beside it as `vendor/d3-LICENSE`, since the minified file carries only the copyright line.

### The preprocessor

mdBook sends a preprocessor the book as JSON and reads the changed book back. The preprocessor is in Rust so that it can reuse two crates: `mdbook-structured-core`, which parses frontmatter exactly as mdbook-frontmatter-render does, and `mdbook-markdown`, which finds links with mdBook's own Markdown options. A preprocessor in another language would need its own YAML and Markdown parsers, which could disagree with those tools on edge cases. The site already needs a Rust toolchain, or a cache, for mdbook-frontmatter-render, so this adds a crate to build but no new toolchain. Built on the `mdbook-preprocessor` crate, the preprocessor makes two passes:
1. **Read.** For each chapter with a source file, it reads the frontmatter and the relative links. It splits the frontmatter off with mdbook-frontmatter-render's rules (an opening `---` line, closed by `---` or `...`), and parses it with `mdbook-structured-core`, the crate mdbook-frontmatter-render uses, so both see the same values. It finds the links with `mdbook-markdown`'s parser, which has mdBook's own Markdown options. A link counts when its path, without `#` or `?`, ends in `.md`, has no scheme and isn't absolute. Its percent-escapes are decoded, and it is resolved against the chapter's folder. It is kept when it names another chapter's source file.
2. **Write.** Each chapter gets, at its end:
   - a `<div hidden>` of `<span data-pagefind-filter="key:value">` elements, one for each value of the configured keys;
   - a `<nav class="backlinks" data-pagefind-ignore>` with a `## Backlinks` heading and a Markdown list of links to the pages that link to it.

   The page holding the marker gets a `<div class="graph-view">` and a `<script type="application/json" class="graph-data">`, holding the nodes (each page's URL from the book root, its title from `SUMMARY.md` and its top-level folder) and the links. For this book that's 37 KB.

The additions go at the end of each chapter so that the frontmatter stays at the top, where mdbook-frontmatter-render looks for it. When that crate's parser rejects a page's frontmatter, the preprocessor adds no filters to that page, and mdbook-frontmatter-render then fails the build.

The graph data goes inside the page because a preprocessor can't write a file into the HTML output: the HTML renderer empties its output folder before it writes (`crates/mdbook-html/src/html_handlebars/hbs_renderer.rs:316-318` in `rust-lang/mdBook` at 2ea30c0). If other pages need the data, such as for a per-page local graph, a command output that runs after `html` (outputs run in name order, as the Pagefind output does) could write a `graph.json` instead.

Backlinks link to `.html` paths, worked out from each chapter's output path, because mdBook's `index` preprocessor renames a `README.md` chapter to `index.md` and can run after this one (`crates/mdbook-driver/src/builtin_preprocessors/index.rs:29-46`). The preprocessor maps a README to `index.html` itself. It resolves the links authors write against the chapter's `source_path`, which keeps the `README.md` name.

### The scripts

- **`graph.js`** runs only on a page with graph data. It loads `vendor/d3.min.js` from the book root and runs a force layout (link, charge and collision forces, plus weak `forceX` and `forceY` pulls toward the centre that keep pages with no links in view), with each page's circle sized by its number of links. Labels show once the view is zoomed in past 1.5× and for the hovered page's neighbourhood. mdBook copies the source folder's non-Markdown files into the output (`hbs_renderer.rs:447`), but from the theme folder only the files that `additional-css` and `additional-js` name, so D3 sits in the source folder to keep it off the other pages.
- **`preview.js`** follows [Quartz](https://github.com/jackyzha0/quartz)'s popovers. For a link in `<main>` to another `.html` page on the same site, it fetches that page once and caches the result, parses it with `DOMParser`, and takes up to 8 top-level elements of its `<main>`, from the top or from the section the link's anchor names. It rewrites their relative `href` and `src` against the fetched page's URL and drops their `id`s. Previews need the site served over HTTP: `fetch` doesn't read `file://` pages.

## Things to know

- **mdBook breaks links to a `README.md`.** It renders the page as `index.html` but rewrites a link to `README.md` as `README.html`: its link fix-up only swaps the extension (`crates/mdbook-html/src/html/tree.rs:1127-1150`). This repo's `docs/` already has such links (two to `review-log/README.md`). The graph counts them, since it resolves links against source files, but the rendered links are broken. Building this repo's site needs a fix: rewriting those links in the preprocessor, renaming the files, or turning off the `index` preprocessor.
- **Links in included files aren't seen.** The preprocessor runs before mdBook's `links` preprocessor, which expands `{{#include}}`, so links in included text add no edges. Links written as raw HTML `<a href>` aren't counted either.
- **The graph marker matches anywhere.** The spike replaces the marker as plain text, so a page that quotes it in a code span or block, as this page does, gets the graph too. A real build should replace it only where the Markdown parser reports it as HTML (`Event::Html` or `Event::InlineHtml` from the `mdbook-markdown` parser the preprocessor already runs).
- **The backlinks heading is a real heading.** It shows in mdBook's on-page table of contents, and on a page that already has a *Backlinks* heading it gets the id `backlinks-1`.
- **The graph shows folders by colour alone.** The legend names each colour, and each circle carries its page's title as a tooltip. A reader who can't tell the colours apart gets the titles but not the grouping. The spike uses D3's ten Tableau colours, which repeat past ten top-level folders.
- **`mdbook-structured-core` has no license file.** Its `Cargo.toml` declares MIT, but neither the 0.1.4 crate nor its repository ([OptimalCNC/mdbook-structured](https://github.com/OptimalCNC/mdbook-structured)) has a license file (checked 2026-12-06). mdbook-frontmatter-render depends on it too. The mdBook crates the preprocessor uses, `mdbook-preprocessor` and `mdbook-markdown`, are MPL-2.0 (mdBook's `LICENSE`).
- **mdBook's own rendering dominates at scale.** With both preprocessors off, the 3000-page book still took 24 s to build, about 8 ms a page, and turning off the print page didn't change that. That time wasn't broken down further.

## Not built or not tried

- A local graph on each page, as Quartz and mkdocs-network-graph-plugin have.
- Previews by touch or keyboard focus, and previews of links in the sidebar.
- A smaller D3 build with only the modules the graph uses (force, zoom, drag, selection, scale-chromatic).
- How projects install `mdbook-graph`, from a crate or release binaries. The template's docs-site wiring task has the same question for mdbook-frontmatter-render.
- Pagefind's filter controls in its Component UI showing these filters.
