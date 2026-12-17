# Knowledge-base site specs

Design: [site-design.md](site-design.md). The terms below are used as follows:
- **The book:** the mdBook book a template renders into a project, whose source folder is `docs/`.
- **The check build:** the build of the book that the project's `check` task runs, locally and in CI.
- **A bundle page** and **a data folder:** as [pages-specs.md](../pages/pages-specs.md) defines them.

## The book

- [ ] **KB-SITE-001**: The book's source folder shall be the project's `docs/`, and its first chapter shall be `docs/README.md`.
- [ ] **KB-SITE-002**: The book shall set `site-url` to the path the site is served under, so that the 404 page served at a missing path at any depth loads its styles, scripts and search.
- [ ] **KB-SITE-003**: The book shall run its preprocessors in this order: the view preprocessor, mdBook's `index`, mdBook's `links`, `mdbook-wayfinding` (registered as `wayfinding`), then `mdbook-mermaid`.
- [ ] **KB-SITE-019**: The book shall set `create-missing = false`, so an entry in `SUMMARY.md` that names no file fails the build.
- [ ] **KB-SITE-020**: The book shall mark none of its preprocessors or outputs optional, so a missing or failing tool fails the build.
- [ ] **KB-SITE-021**: The project's build, serve and `check` tasks shall run `mdbook-wayfinding install` and `mdbook-mermaid install` before running mdBook, and the book's tracked `book.toml` shall already list the files they write, so the install steps change no tracked file.
- [ ] **KB-SITE-022**: The book's build folder and the files the install steps write shall be gitignored.
- [ ] **KB-SITE-004**: The book shall have an `html` output with mdBook's built-in search disabled, and a `pagefind` command output that indexes the `html` output's files on every build, each `mdbook serve` rebuild included.

## Search

- [ ] **KB-SITE-005**: The book's theme shall replace mdBook's search button with Pagefind's search trigger, opened by the `/` key.
- [ ] **KB-SITE-006**: Each Pagefind search result shall be titled with its chapter's title from `SUMMARY.md`.
- [ ] **KB-SITE-007**: Pagefind's index shall hold each chapter page's main content, and shall leave out the print page, the 404 page and the sections `mdbook-wayfinding` adds.
- [ ] **KB-SITE-008**: When the site is served under a sub-path, search results shall link to pages under that sub-path.
- [ ] **KB-SITE-009**: Pagefind's search shall offer a filter by `type`, and a filter by `tags` once any page carries `tags`.
- [ ] **KB-SITE-010**: Pagefind's search trigger and results shall use mdBook's colours, in each of mdBook's five themes, and mdBook's fonts.

## Diagrams

- [ ] **KB-SITE-011**: The book shall render each `mermaid` code block in a chapter as a diagram.
- [ ] **KB-SITE-012**: When a `mermaid` code block in any Markdown file under `docs/`, other than a block that holds a line `%% lint-exception: <reason>`, doesn't parse under `merman`'s lint, the project's `check` task shall fail, naming the file.
- [ ] **KB-SITE-027**: Where `mermaid` blocks carry the exception line of KB-SITE-012, the project's `check` task shall list each block it skipped in its output, by file and line.
- [ ] **KB-SITE-029**: When a block carrying the exception line of KB-SITE-012 parses under `merman`'s lint, the project's `check` task shall report it as an exception no longer needed.
- [ ] **KB-SITE-030**: When running the plugins' install steps changes a tracked file, the project's `check` task shall fail, naming the file.

## Checks

- [ ] **KB-SITE-013**: The project's `check` task shall build the book, and shall fail when the build fails.
- [ ] **KB-SITE-014**: The check build shall run `mdbook-wayfinding` with `missing-keys` set to `error`, through the environment override, and the book shall set `missing-keys` to `warn` for every other build.
- [ ] **KB-SITE-015**: The book shall set `mdbook-wayfinding`'s `required-keys` to `type` and `description`, its `kind-key` to `type`, and a `kinds` entry with a label, a distinct letter, a shape and a distinct `order` for each kind the pages design lists, in that design's table order, and for `task` last, marked `generated-only`.
- [ ] **KB-SITE-028**: Among the starting bundle pages the template renders, the book shall list in `SUMMARY.md` a chapter, carrying `type: reference`, whose content holds the marker `<!-- wayfinding: health -->`.
- [ ] **KB-SITE-025**: The book shall set `mdbook-wayfinding`'s `health-exclude` and `related-exclude` to match the generated task pages and the view pages that list them.
- [ ] **KB-SITE-026**: Where a project keeps data folders under `docs/`, the project's configuration shall name them, and the check of KB-SITE-016 shall leave their files out, except each folder's `README.md`.
- [ ] **KB-SITE-031**: When a data folder the project names has no `README.md`, the project's `check` task shall fail, naming the folder.
- [ ] **KB-SITE-016**: When a bundle page is missing from `SUMMARY.md`, the project's `check` task shall fail, naming the page.
- [ ] **KB-SITE-023**: The project's mdbook-lint configuration shall turn on its `MDBOOK` rules, turn off its general Markdown rules, make a warning fail the run, and set MDBOOK005's `exclude_readme` to `false`, with MDBOOK005's `ignore_patterns` matching each data folder's files other than its `README.md`.
- [ ] **KB-SITE-024**: Where the project publishes its site, the publishing job shall deploy the check build's own output, from a CI run whose `check` task passed, built with `SOURCE_DATE_EPOCH` unset so its health page is judged at build time.

## Tools

- [ ] **KB-SITE-017**: The project shall pin mdBook, Pagefind, `mdbook-wayfinding`, `mdbook-mermaid`, `merman`, mdbook-lint and the view preprocessor in its mise configuration, each installed from a prebuilt binary, in a form Renovate updates.
- [ ] **KB-SITE-018**: The project shall render a mise task that serves the book locally with live reload, and one that builds it.
