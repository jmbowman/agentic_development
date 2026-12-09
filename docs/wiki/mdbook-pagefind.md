# mdBook with Pagefind search and rendered frontmatter

The [docs-site prior-art note](../prior-art/2026-10-23-docs-site-search-and-graph-features.md#verdict) chose mdBook as the docs-site generator, with [Pagefind](https://github.com/Pagefind/pagefind) replacing its built-in search and [mdbook-frontmatter-render](https://github.com/OptimalCNC/mdbook-frontmatter) showing each page's YAML frontmatter. This page records a spike (AD-252) that put those three together on a sample of this repo's docs, and gives the setup that worked. Backlinks, the graph view and hover previews were a separate spike: see [Backlinks, a graph view and hover previews for mdBook](mdbook-graph-preprocessor.md).

Tried on Linux x86_64 on 2026-11-28, with mdBook 0.5.4, Pagefind 1.6.0 (its Component UI) and mdbook-frontmatter-render 0.1.1, in Chromium through Playwright. The sample had 11 pages: a short intro page, the HLD, the task-tracker design and specs, the review-wave decision, the Orca guide, the two 2026-10-23 prior-art notes, and three made-up knowledge-base pages with OKF frontmatter (`description`, `type`, `tags`, a nested `verified`, `stale_after`). macOS, Windows, arm64 and a real GitHub Pages deploy haven't been tried.

## Results

| Check | Result |
|---|---|
| Relative `.md` links, including `../../x.md` and `x.md#anchor` | Rendered as `.html` links that resolve |
| Frontmatter on real pages (LID's `parent` and `prefix`, a decision's `node`) and on OKF pages | Rendered as a ribbon of labelled values below the page's `<h1>`; a nested mapping such as `verified` folds into a disclosure. Its styles follow mdBook's themes, light and dark |
| Invalid YAML frontmatter | Fails the build (`mdbook build` exits 101), naming the file, line and parse error |
| Search ranking and excerpts | BM25 ranking, stemming ("stemming" finds "stemmed"), highlighted excerpts, quoted phrase search |
| Results per heading | Each page result lists sub-results that link to the matching sections |
| Typo tolerance | None: Pagefind matches prefixes and stems only, as the prior-art note found |
| Filters from frontmatter | Work, but only from markup the page carries (`data-pagefind-filter`); mdbook-frontmatter-render emits none. See [Filters need a preprocessor](#filters-need-a-preprocessor) |
| Index refresh in `mdbook serve` | Works with no wrapper script: a custom mdBook output runs Pagefind after every rebuild and before the browser reloads. An edit was searchable 0.55 s after it was saved |
| A site served under a sub-path, as a GitHub Pages project site is | Works on chapter pages and on the 404 page at a nested missing URL, once `book.toml` sets `site-url` and the template sets Pagefind's base URL and bundle path. Tried with a local server that answers missing paths with `404.html`, as GitHub Pages does |
| Index build time and size | About 0.2 s and 916 KB for the sample, UI files included |

## Setup

### book.toml

```toml
[preprocessor.frontmatter]
command = "mdbook-frontmatter"
before = ["links"]
renderers = ["html"]

[output.html]
theme = "theme"
# A GitHub Pages project site; `mdbook serve` overrides it to "/".
site-url = "/<repo>/"
additional-css = ["theme/pagefind-theme.css"]

[output.html.search]
enable = false

# Runs after the html output on every build, including each `mdbook serve` rebuild.
[output.pagefind]
command = "pagefind --site ../html --exclude-selectors '.mdbook-frontmatter, style'"
```

With two outputs, mdBook writes the HTML to `book/html/` rather than `book/`, and `mdbook serve` serves that folder. The `pagefind` output works because of three things in mdBook 0.5.4's source (`rust-lang/mdBook` at 2ea30c0):
- outputs run in name order, so `html` runs before `pagefind` (`crates/mdbook-core/src/config.rs:236`, a `BTreeMap`);
- a command output runs with its own output folder, `book/pagefind/`, as its working directory (`crates/mdbook-driver/src/builtin_renderers/mod.rs:54`), hence `--site ../html`;
- `mdbook serve` rebuilds with every output and sends the reload only after the build (`src/cmd/watch/native.rs:93-97`, `poller.rs:63-66`).

A plain `pagefind --site book` run after `mdbook build` works too, but not with `mdbook serve`: the HTML output empties its folder on every build (`crates/mdbook-html/src/html_handlebars/hbs_renderer.rs:316-318`), which deletes the index.

Pagefind reads a `pagefind.yml` only from its working directory, which for the output is `book/pagefind/`, so its options go on the command line. The exclusions keep the frontmatter ribbon and the ribbon's inlined `<style>` out of the index; the ribbon's values stay visible on the page.

`site-url` matters for the 404 page. GitHub Pages serves `404.html` for any missing URL, at whatever depth was asked for, so mdBook renders that page with an empty `path_to_root` and a `<base href>` set to `site-url`, which defaults to `/` (`hbs_renderer.rs:168-181`). Without it, the 404 page's styles, scripts and search load from the domain root. `mdbook serve` sets it to `/` for local preview (`src/cmd/serve.rs:66-67`).

Each build logs `WARN Error writing the RenderContext to the backend, Broken pipe`. mdBook sends a command output the book as JSON on standard input, Pagefind doesn't read it, and mdBook logs the error and carries on (`builtin_renderers/mod.rs:66-70`).

### Theme override

Generate mdBook's theme with `mdbook init --theme`, keep only `theme/index.hbs`, and change it in four places:

1. **In `<head>`,** load the Component UI and give each page its chapter title:
   ```handlebars
   <link href="{{ path_to_root }}pagefind/pagefind-component-ui.css" rel="stylesheet">
   <script src="{{ path_to_root }}pagefind/pagefind-component-ui.js" type="module"></script>
   {{#if chapter_title}}
   <meta data-pagefind-meta="title[content]" content="{{ chapter_title }}">
   {{/if}}
   ```
   Without the `<meta>`, Pagefind titles every result with the first `<h1>` on the page, which is the menu bar's book title. The title comes from `SUMMARY.md`, not from the page's own heading. Reading it from an attribute keeps commas in titles from splitting Pagefind's metadata list.
2. **Replace the search button,** together with the `{{#if search_enabled}}` … `{{/if}}` block around it, with `<pagefind-modal-trigger compact shortcut="/"></pagefind-modal-trigger>`. Leave the trigger outside any conditional: with mdBook's search disabled, `search_enabled` is false, so a trigger inside that block never renders. The `/` shortcut matches mdBook's.
3. **After the menu bar,** add the modal and a config element whose paths are worked out from the page's location:
   ```handlebars
   <pagefind-modal></pagefind-modal>
   <script>
       (function () {
           var root = new URL(path_to_root || './', document.baseURI).pathname;
           var cfg = document.createElement('pagefind-config');
           cfg.setAttribute('base-url', root);
           cfg.setAttribute('bundle-path', root + 'pagefind/');
           document.currentScript.after(cfg);
       })();
   </script>
   ```
   Pagefind stores result URLs from the site root, so under `/<repo>/` they need `base-url`. The Component UI loads as a module script, which has no `document.currentScript`, so it can't find the bundle from its own URL and always falls back to `/pagefind/` (verified in the bundled `pagefind-component-ui.js`); set `bundle-path` from the same root. Resolving against `document.baseURI` rather than `location.href` is the same on chapter pages, which have no `<base>`, and follows `site-url` on the 404 page.
4. **Mark the indexed content** with `<main{{#unless (or is_print (eq path "404.md"))}} data-pagefind-body{{/unless}}>`. That keeps the sidebar and navigation out of the index, and leaves out `print.html` (every chapter in one page) and `404.html`.

The other `{{#if search_enabled}}` blocks, for the search bar and the search scripts, can stay: with search disabled they render nothing.

### Colours

The Component UI has a light palette and a `data-pf-theme="dark"` switch. Mapping its variables onto mdBook's makes all five mdBook themes apply. Pagefind's stylesheet sets them on `:root` and loads after `additional-css`, so the override needs the stronger `html:root`:

```css
html:root {
    --pf-text: var(--fg);
    --pf-text-secondary: var(--sidebar-non-existant);
    --pf-text-muted: var(--icons);
    --pf-background: var(--bg);
    --pf-border: var(--searchbar-border-color);
    --pf-border-focus: var(--links);
    --pf-hover: var(--theme-hover);
    --pf-mark: var(--fg);
    --pf-outline-focus: var(--links);
    --pf-skeleton: var(--theme-hover);
    --pf-skeleton-shine: var(--bg);
}
```

The compact trigger shows as a bordered box in the menu bar rather than as one of mdBook's icon buttons. Matching mdBook's look is cosmetic CSS work that the spike left undone, and so is styling the search results themselves.

### The frontmatter ribbon at the bottom

mdbook-frontmatter-render puts the ribbon straight after the page's `#` heading, before the first paragraph, and has no setting to move it. CSS can move it to the end of the page, since the ribbon is a direct child of `<main>`. In the theme, give `<main>` a class on single-chapter pages, leaving out `print.html`, whose one `<main>` holds every chapter and would collect all their ribbons at its end:

```handlebars
<main{{#unless (or is_print (eq path "404.md"))}} data-pagefind-body{{/unless}}{{#unless is_print}} class="chapter-page"{{/unless}}>
```

Then, in an `additional-css` file:

```css
main.chapter-page { display: flex; flex-direction: column; }
/* Flex items' margins don't collapse, so keep only top margins between blocks. */
main.chapter-page > * { margin-bottom: 0; }
/* mdBook wraps tables in a div with no top margin of its own. */
main.chapter-page > .table-wrapper { margin-top: 1em; }
main.chapter-page > .backlinks { order: 1; }
main.chapter-page > .mdbook-frontmatter { order: 2; margin-top: 2em; }
```

The `.backlinks` line applies with the [graph preprocessor](mdbook-graph-preprocessor.md), whose backlinks section then comes before the ribbon. Tried in the AD-253 spike (2026-12-08, Chromium on Linux), comparing every gap between top-level blocks with the CSS on and off on three pages: gaps between paragraphs, lists, code blocks and tables stayed the same, and the gap below a heading shrank from 19-21 px to 16 px. Any other block that, like the table wrapper, has no top margin of its own needs a rule of the same kind, so check every gap on a real build. Changing mdbook-frontmatter-render instead would be a small change, since the ribbon's position is one line (`src/adapter.rs:19` in 0.1.1), but it reads no settings yet.

## Things to know

### The first chapter

mdBook writes `index.html` as a second copy of the first chapter (`hbs_renderer.rs:126-132`), which Pagefind indexes as a duplicate of that page. Make the first chapter an `index.md` intro page: mdBook renders it to `index.html` itself, so no copy is made. A `README.md` renders to `index.html` too, but links to it break ([links to a `README.md`](mdbook-graph-preprocessor.md#things-to-know)).

### Filters need a preprocessor

Pagefind takes filters only from `data-pagefind-filter` markup in the HTML. A hidden `<span data-pagefind-filter="type:concept" hidden></span>` in a page's Markdown gave a working `type` filter, with or without a search term. mdbook-frontmatter-render's ribbon carries no such attributes, so filtering on frontmatter (`type`, `tags`) needs a preprocessor that emits them from each page's frontmatter. The [custom graph preprocessor](mdbook-graph-preprocessor.md) does, and the filters work.

### Installing the tools

- **mdBook:** in mise's registry (`aqua:rust-lang/mdBook`).
- **Pagefind:** not in mise's registry, but `github:Pagefind/pagefind` installs its static release binary. It is also on PyPI.
- **mdbook-frontmatter-render:** publishes no release binaries, only a crate, so it installs with `cargo install mdbook-frontmatter-render --locked`. That takes about 30 seconds on a machine with Rust, and CI would need a Rust toolchain or a cache. Whether mise's `cargo:` backend with Renovate suits this hasn't been tried; the template's docs-site wiring task carries that question.

### `mdbook serve` on a busy Linux machine

mdBook's watcher reads only the nearest `.gitignore` above the book (`src/cmd/watch.rs:74-79`) and drops changes to paths it ignores, so a book in a folder that the repo ignores never rebuilds. A `.gitignore` in the book's own folder fixes that.

On the machine used for the spike, the native file watcher didn't rebuild after edits and logged no error. That machine had more inotify instances open (136) than its per-user limit (128), which is the likely cause. `mdbook serve --watcher poll` worked. Raising `fs.inotify.max_user_instances` is the other fix.

## Not tried

- Pagefind's older Default UI, and narrow screens.
- A whole `docs/` tree: the sample had 11 pages.
