---
parent: knowledge-base
prefix: KB-WAY
---

# mdbook-wayfinding

## Context and Design Philosophy

`mdbook-wayfinding` is an mdBook preprocessor that helps a reader of a book find the next page to read, and helps its maintainer find the pages readers can't reach. It reads the links written in page bodies and each page's YAML frontmatter, and writes, at build time, the views [the graph-views note](../../../prior-art/2026-12-09-useful-docs-site-graph-views.md#verdict) found to have a purpose:
- on each page, the pages that link to it and the pages it links to, grouped by kind, with a small drawing of that one-hop neighbourhood;
- on each page, a Related list that combines link and text signals and says why each entry is there;
- on each page, its frontmatter as a ribbon, and its frontmatter values as search-filter markup;
- on a page the book chooses, a docs-health report;
- on every page, a script that previews a linked page on hover or focus.

Everything but the previews is plain HTML and SVG written into the chapter, so a page needs no graph library, and the output is the same on every build of the same input and report instant. The preprocessor is general: nothing in it is specific to LID or this system. Page kinds, their labels and shapes come from `book.toml`, and so do the names of the keys it reads, which default to the Open Knowledge Format's (`type`, `description`, `status`, `stale_after`).

It is written in Rust on the `mdbook-preprocessor` crate, and finds links with the `mdbook-markdown` parser, which has mdBook's own Markdown options, so it parses each Markdown link exactly as mdBook does. It lives in a repository of its own and ships prebuilt binaries for Linux and macOS on x86_64 and arm64, and Windows on x86_64.

```mermaid
flowchart TB
  IN["book from mdBook<br/>(after links)"] --> READ["read: frontmatter,<br/>body links, text"]
  READ --> GRAPH["link graph<br/>and text index"]
  GRAPH --> PAGE["per page: links, Related,<br/>ribbon, filters"]
  GRAPH --> HEALTH["health page"]
  PAGE --> OUT["book back to mdBook"]
  HEALTH --> OUT
```

## Configuration

All settings live under `[preprocessor.wayfinding]` in `book.toml`, and each has a default, so an empty table works on any book whose pages either open with frontmatter or don't open with a `---` line (Reading the book).

| Key | Default | Meaning |
|---|---|---|
| `kind-key` | `"type"` | The frontmatter key whose value is a page's kind |
| `kinds` | none | A table per kind: `label` (the group label, in readers' words), `letter` (one character drawn in the node) and `shape` (`circle`, `square`, `diamond`, `triangle`, `hexagon`), plus an integer `order` that sets the order of groups in lists. All four are required. An optional `generated-only = true` marks a kind only generated pages may carry (task pages, for one), so a hand-written page carrying it is reported as `missing-keys` reports an unknown kind |
| `description-key` | `"description"` | The frontmatter key whose value previews show as the page's summary |
| `status-key` | `"status"` | The key whose value `draft` or `deprecated` exempts a page from some health lists |
| `review-key` | `"stale_after"` | The key holding the RFC 3339 instant from which a page is overdue for review: a date-time with an offset, or a full date, which means the start of that day in UTC, as OKF §5 has consumers read it |
| `filter-keys` | `["type", "tags"]` | Frontmatter keys written as Pagefind filter markup |
| `required-keys` | `[]` | Keys every page from a source file must carry, with a value that isn't empty or null |
| `missing-keys` | `"warn"` | `"warn"` or `"error"`: what a page from a source file that lacks a required key, or, when `kinds` is set, has a kind the book doesn't configure or a `kind-key` value that isn't a string, does to the build |
| `ribbon-hide` | `[]` | Frontmatter keys left out of the ribbon |
| `related-count` | `5` | The most entries a Related list shows |
| `neighbourhood-cap` | `8` | The most pages drawn in each of the neighbourhood drawing's three groups before "+N more"; at least 1 |
| `duplicate-threshold` | `0.9` | The text score, from 0 to 1, at or above which the health page lists two pages as possible duplicates |
| `standalone-key` | `"x-wayfinding-standalone"` | The key whose value `true` exempts a page from the health page's orphan and unreachable lists |
| `health-exclude` | `[]` | Globs over the paths pages are known by (a page's source path when it has one, Reading the book) left out of the health page's lists, though their links still count (generated pages, for one) |
| `related-exclude` | `[]` | Globs over the paths pages are known by, as for `health-exclude`, never offered in a Related list and left out of the text weights' page counts and the possible-duplicate pairs, though they get their own Links and Related sections (generated task pages, for one) |

`related-count` is at least 1. A key the design doesn't define, a value of the wrong type or outside its allowed values or range, or two kinds with the same `order`, fails the build, naming the key; like every check the preprocessor makes, it runs in the `html` renderer's pass only (Reading the book).

The table is registered as `[preprocessor.wayfinding]` with `command = "mdbook-wayfinding"`, so other preprocessors order themselves against it by the name `wayfinding`. `missing-keys` can be overridden for one build by mdBook's environment configuration (`MDBOOK_PREPROCESSOR__WAYFINDING__MISSING_KEYS=error`), which is how a project's check build fails on a missing key while every other build only warns.

A page with no kind, a kind value that isn't a string, or a kind the book doesn't configure, is drawn as a generic page (a circle with no letter) and listed under "Other pages", after every configured group.

**Installing the assets.** `mdbook-wayfinding install` writes the preview script and the stylesheet for the views into the book's theme folder and adds them to `additional-js` and `additional-css` in `book.toml` if they aren't there, as `mdbook-mermaid install` does for its assets. Running it again replaces the files with the binary's own copies. Each file carries the version of the binary that wrote it, and on an `html` build the preprocessor warns when the copies in the theme folder carry a version other than its own, so an upgrade without a fresh `install` doesn't go unnoticed (KB-WAY-CFG-010).

## Reading the book

The preprocessor runs after mdBook's `index` and `links` preprocessors. For a renderer other than `html` it only removes each chapter's frontmatter, so no renderer shows a page's own frontmatter; for `html` it does everything below. A page is a chapter with a path, from a source file or generated by another preprocessor; a draft chapter, listed in `SUMMARY.md` with no file, isn't a page, and appears in no list, drawing or count. A page is known by its source path when it has one (which keeps a `README.md` name after mdBook's `index` preprocessor renames the chapter's path to `index.md`), and by its path otherwise. For each page it:

1. **Splits off the frontmatter.** A page whose content starts with a `---` line, closed by a later line that is `---` or `...`, has frontmatter between them. With no closing line, the page has no frontmatter, and the `---` stays as body text. So a page that opens with a thematic break (`---`) and has another `---` line further down is read as having frontmatter, and fails the build when the lines between aren't a YAML mapping. The block is parsed as a YAML 1.2 mapping (core schema); a block that doesn't parse, isn't a mapping or repeats a key fails the build with the page's source path, the line and the parser's message, whatever `missing-keys` is (in a preview build too), since a page whose frontmatter can't be read can't be shown correctly. The check runs in the `html` renderer's pass, which every site build has; another renderer's pass only removes the block. The block is removed from the chapter, so mdBook never renders it. A `---` block anywhere but at the start of the content (an included file's frontmatter, for one) is body content.
2. **Finds the body links.** It parses the rest with `mdbook-markdown` and takes each link whose destination, without its `#` fragment or `?` query, ends in `.md` or `.html`, has no URL scheme and doesn't start with `/`. The path is percent-decoded and resolved against the folder of the page's source file (or of its path, for a generated page), and the link is kept when it names another page: a `.md` link by that page's source path or path, a `.html` link by the HTML file mdBook writes for it. Links in code spans and code blocks aren't links to the parser and don't count, nor do links from a page to itself.
3. **Notes what it can't see.** A raw HTML link (`<a href="…">`) whose relative path, resolved the same way, names another page doesn't count, and nor does a Markdown or HTML link with no URL scheme whose path starts with `/` and ends, without fragment and query, in `.md` or `.html`, whether or not it resolves to a page: on a site served under a sub-path (`/<repo>/`), a working link of that form names no page when resolved from the book alone. These are hidden links. When any page holds one, the link graph is marked incomplete. A hidden link names a page, for the exemptions that depend on it (the health page's orphans, the Links section's note), when its path, with the path of `output.html.site-url` removed from its start where it starts with it, resolves from the book's root to that page. Links to anything that isn't a page (images, downloads) are ignored.
4. **Takes its text.** The words of the body (headings, paragraphs, list items and table cells, without code, link destinations or HTML) feed the text-similarity signal.

Links in `SUMMARY.md` aren't chapter content and never count, so a page reached only from the sidebar has no inbound body links.

**Links to a `README.md`.** mdBook renders a `README.md` chapter as `index.html` but rewrites a Markdown link to it as `README.html`. When mdBook's `index` preprocessor has renamed a page (its source file is `README.md` and its path is `index.md`), the preprocessor rewrites the destination of each body link to that page from `README.md` to `index.md`, keeping any fragment, so mdBook renders a working `index.html` link. A book that turns `index` off keeps its `README.md` pages and links as they are.

## Per-page views

Each page gets these at its end, in this order. Each is an HTML block marked `data-pagefind-ignore` (with no value, so Pagefind still reads the filters inside it but indexes none of its text). A block with a heading has exactly one, a level-2 HTML heading whose `id` is prefixed `wayfinding-` so it can't collide with an author's heading; the titles and labels inside a block aren't headings.

### Links

A section headed **Links**, holding:
- **a neighbourhood drawing,** an SVG laid out at build time: the page in the middle, pages that link to it on the left, pages it links to on the right, and pages linked both ways between them, each drawn as its kind's shape and letter with its title beside it, and each a link to that page. Each of the three groups shows at most `neighbourhood-cap` pages, chosen by the Related score and then book order, with pages matching `related-exclude`, which have no Related score, after the rest in book order, and a "+N more" note for those left out. The drawing uses the theme's text and link colours and tells nothing by colour alone; it carries a text alternative saying how many pages link each way.
- **two lists** beside it: **Pages that link here** and **Pages this links to**, each titled by a label tied to the list (`aria-labelledby`) rather than a heading, and each grouped under its kinds' labels in the configured order, entries in book order. A page linked both ways appears in both. These lists hold every body link, whatever the drawing's cap. When the page holds a hidden link (step 3 of Reading the book: a raw HTML link to a page, or a `/` link to a `.md` or `.html` path) or a hidden link names it, the section also says that some of its links aren't shown (KB-WAY-LINK-010).

A page with no body links in either direction gets the heading and a sentence saying so, and no drawing.

### Related

A section headed **Related**, listing at most `related-count` other pages, each a link to the page by its title, followed by the reasons it is listed. The score combines:
- **direct links:** 1 for a body link one way, 2 for links both ways, weighted most;
- **co-citation:** pages that other pages link to together with this one. Each page that links to both adds one weight, chosen by the closest its two links sit (same paragraph or list item, same section, same page), and the weights are summed;
- **bibliographic coupling:** pages that link to the same pages as this one, counted as the number of pages both link to;
- **text similarity** between the two pages' text (below).

Co-citation is divided by the square root of the product of the two pages' counts of inbound linking pages, and bibliographic coupling by the square root of the product of their counts of outbound linked pages: this cosine normalisation damps hubs, so a hub that many pages link to doesn't fill every list. Each signal is then divided by its largest value among the page's candidates before they are summed (a signal no candidate scores on contributes nothing), which balances the signals against each other, and the direct-link weight exceeds each other weight. Pages matching `related-exclude` are never candidates. A small fixed bonus lifts a page with no inbound body links when it already scores on another signal; it gives no reason of its own. There is no minimum score: a page lists its best `related-count` candidates with a score above zero, and when no candidate scores above zero, the section says so in a sentence. Ties break by book order, so the list is the same on every build. Each entry gives its reasons in words: "links here", "linked from here", "also linked from N pages that link here", "links to N of the same pages", "similar wording: *term*, *term*".

### Text similarity

The text signal is the preprocessor's own code: a TF-IDF cosine between every pair of pages, after starlight-related-articles' scorer ([the related-pages note](../../../prior-art/2026-12-14-related-pages-text-similarity.md)).

1. **Terms.** Each page's text (above) and its title (from `SUMMARY.md`, or the one the generating preprocessor gave it) are split into words at Unicode word boundaries and folded to lower case; numbers and words of one letter are dropped. The language is the primary subtag of the book's `book.language` (`en` for `en-GB`; English when it is unset). Stop words are removed where the `stop-words` crate has an NLTK list for that language, a short list of function words that NLTK took from Snowball's own lists, and the words are stemmed where Snowball has a stemmer for it, each independently of the other; a value naming no known language gets neither. The title's terms count three times, since a title states what the page is about.
2. **Weights.** A term's weight on a page is `(1 + ln tf) × ln(N / df)`, where `tf` is its count on the page, `N` the number of pages not matching `related-exclude` and `df` the number of those holding it; a term on every such page weighs nothing, and so does a term only pages matching `related-exclude` hold. Each page's weights are scaled to unit length; a page whose weights are all zero (no text, or only words every page holds) keeps them at zero, and its text score with every page is 0.
3. **Score.** Two pages' text score is the dot product of their weights, between 0 and 1.

The scores are the same on every platform: logarithms come from a pure-Rust maths library rather than the platform's, whose precision Rust leaves unspecified, and every sum runs over terms in sorted order. A crate upgrade that changes the stemmer's output can change the lists, as any input change can.

The reason a text score gives is "similar wording", followed by up to three of the terms that contribute most to the score, ties in term order, each shown in the form it most often takes on the two pages, ties in byte order, so a reader sees what the pages share.

A pair of pages not matching `related-exclude` whose text score is at or above `duplicate-threshold` is listed on the health page as a possible duplicate, since two pages that say the same thing break the one-home-per-fact rule.

### Frontmatter ribbon

A definition list of the page's frontmatter in the order written, leaving out `ribbon-hide` keys and keys whose value is empty or null, headed by nothing and styled small. A configured kind is shown by its label, any other kind value as written. A list of scalars is shown inline, its items separated by commas. A mapping, or a list holding a mapping, folds into a disclosure that names how many entries it holds. Values are escaped as text. A page with no keys left gets no ribbon.

### Filter markup

A hidden element holding one `data-pagefind-filter="<key>:<value>"` span for each scalar value of each `filter-keys` key the page carries; each scalar item of a list is its own value, and mappings are skipped. Where the page's `description-key` value is a string, the same element carries it, marked for the preview script to read.

## Health page

Each occurrence of the HTML comment `<!-- wayfinding: health -->`, where the Markdown parser reports it as HTML and not inside code, is replaced by the report. The report gives the instant it was judged against, then these lists, each with a count, leaving out pages matching `health-exclude`:

| List | A page is listed when | Exempt |
|---|---|---|
| Orphans | no other page's body links to it | the first chapter; the pages holding the report; a page a hidden link names; a `status-key` value of `draft` or `deprecated`; a `standalone-key` value of `true` |
| Dead ends | its body links to no other page | the pages holding the report; a page holding a hidden link (Reading the book, step 3); a `status-key` value of `draft` or `deprecated` |
| Unreachable | no chain of body links leads to it from the first chapter | the first chapter; the pages holding the report; a `status-key` value of `draft` or `deprecated`; a `standalone-key` value of `true`. The list is withheld, with a note naming the pages that hold the links the graph can't see, when the graph is incomplete |
| Overdue | it carries a `review-key` value at or before the report's instant, a full date counting as the start of that day in UTC, or one that is neither an RFC 3339 date-time with an offset nor a full date (shown as malformed) | a `status-key` value of `deprecated` |
| Missing keys | it comes from a source file and either lacks a `required-keys` key or, while `kinds` is set, has a kind the book doesn't configure or configures as `generated-only`, or a `kind-key` value that isn't a string | none |
| Possible duplicates | it and another page, neither matching `related-exclude`, have a text score at or above `duplicate-threshold`; listed as pairs with their score, the earlier page in book order first in each pair, pairs highest score first, then in book order of the first page, then of the second. A pair is left out when either page matches `health-exclude` | none |
| Most linked | it is among the first ten pages by count of pages whose body links to it, counts tied in book order; pages with none aren't listed | none |

Lists are in book order unless the table says otherwise. The first chapter is the first page in book order (a draft chapter isn't one); with no pages, the report's lists are empty. A page without a `review-key` value, or whose value is empty or null, is never overdue. The report's instant is the one `SOURCE_DATE_EPOCH` gives when that is set to an integer that names an instant the preprocessor can represent, so CI builds repeat; when it is unset, or set to anything else (with a warning), it is the build's own clock. The page reports and never fails the build.

## Hover previews

A script, which `mdbook-wayfinding install` puts in the book, shows a preview of a linked page when the pointer rests on a link to another page of the book for 300 ms, or when the link gets keyboard focus. It fetches the page once and caches it, and shows its title, its description when it has one, and the top of its content, or the section a link's fragment names (the top, when no section has that id), up to eight blocks, leaving out the wayfinding sections. When the fetch fails (a missing page, a network error, a page opened from `file://`), no preview shows and nothing is cached, so the next hover tries again. The preview closes when the pointer and focus leave the link and the preview, or on Escape.

## Errors and limits

- **Missing keys** warn, naming each page and key, or fail the build under `missing-keys = "error"`.
- **Determinism:** the same book, configuration and report instant give byte-identical output.
- **Speed:** on a 3000-page book the preprocessor takes at most a few seconds, a small part of mdBook's own rendering time at that size.

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Views | Per-page links with a one-hop drawing, Related, a health page | A whole-site force graph (the spike's); a local graph drawn by a client script | Readers navigate one hop at a time and use local and diagnostic views; whole-site graphs read as decorative ([the graph-views note](../../../prior-art/2026-12-09-useful-docs-site-graph-views.md#verdict)) |
| Text-similarity route | The preprocessor's own TF-IDF cosine, with a stemmer and stop words from crates | The `bm25` crate's scorer; Tantivy's more-like-this; reusing Pagefind's index | `bm25`'s scorer would need a wrapper to fix its tie order and costs time proportional to the product of two pages' lengths for each pair, when only its tokenizer's steps are wanted; Tantivy picks its terms in hash order, which only a fork could fix, and brings a search engine for one job; Pagefind's index is built after every preprocessor has run ([the related-pages note](../../../prior-art/2026-12-14-related-pages-text-similarity.md)) |
| Stop words | The `stop-words` crate's NLTK list for the stemmer's language (198 English words: Snowball's list plus contraction fragments) | Stopwords ISO's list (the crate's default, 1,298 English words); Snowball's own list copied in | The ISO list drops content words a docs page is about (`page`, `state`, `test`, `system`); the NLTK lists derive from Snowball's, so they match the stemmer, and come from a crate Renovate updates. The lists' own licences are checked before the first release (AD-453) |
| Stemming | Snowball stemming and stop words for the book's language | No stemming, with a short list of structural stop words (starlight-related-articles) | On a docs site most pages have few words in common, and "link", "links" and "linked" sharing a stem is the overlap that finds a related page; IDF already discounts words on every page, but not plural and tense forms |
| Cut-off on the text score | None: any score above zero can list a page | starlight-related-articles' configurable minimum; internal-link-suggester's 0.05 floor | A page with few links still gets a list, and each entry's reason shows how it was earned, so a weak match reads as one; a floor would leave sparse pages with empty lists, the case the text signal exists for |
| Platform-independent scores | A pure-Rust maths library for logarithms, sums in sorted term order | The platform's `f64::ln`; rounding scores before ranking | Rust leaves `ln`'s precision to the platform, so a tie could break differently on another machine; rounding only moves the boundary where that happens |
| Shared terms in the reason | Up to three, in their most common surface form | "similar wording" alone | Naming what the pages share is the explanation readers need to judge the entry (relatinator's `explainRelated`) |
| Near-duplicates | Listed on the health page above `duplicate-threshold` | Not listed; a separate MinHash pass | The cosine is already computed; a maintainer applying one home per fact needs the candidates |
| Backlinks | The Links section's two lists | A separate Backlinks section | One section answers "what links here?" and "where does this lead?" together, beside the drawing of the same links |
| List titles and kind-group labels | Labels tied to their lists; each appended section has one heading, its own | Nested headings: the section at level 2, list titles at 3, group labels at 4 | mdBook's sidebar lists the current page's headings (`sidebar-header-nav`, on by default), so nested headings would add up to eight sidebar entries to every page for lists a screen reader already reaches as labelled lists |
| One-way links on the health page | Not listed | mdroots' missing-backlinks list | Every page already shows the pages that link to it, so a link's reverse is always visible; on a docs site most links are one-way by design, and the list would bury the useful ones |
| Where it runs | After `index` and `links`; full views for `html`, frontmatter removal only for other renderers | Before `links`; `html` only | Links in included text then count where readers see them; no renderer shows a page's own frontmatter (a `---` block elsewhere is body text) |
| Assets | Written by an `install` command from the binary's own copies, each carrying the binary's version, with a build-time warning when the installed copies' version differs from the preprocessor's | Inlined into every page; shipped separately by each template | Matches the binary's version each time `install` runs, as `mdbook-mermaid install` does, without adding the script to each page; the warning catches an upgrade that skipped `install` |
| `.html` and site-absolute links | `.html` links to a page count; links starting with `/` mark the graph incomplete | Count only `.md` links | An author may link a page's rendered name; a `/` path depends on where the site is served, so it can't be resolved from the book alone |
| The ribbon | Drawn by this preprocessor, at the page's end | mdbook-frontmatter-render with a CSS reorder | The preprocessor already parses frontmatter; one fewer tool to install, which has no release binaries, and no theme override to move the ribbon |
| README links | Rewritten to `index.md` | Leave them broken; rename the files; turn off mdBook's `index` preprocessor | Renaming breaks GitHub's folder view; without the `index` preprocessor a folder URL has no page |
| Health page placement | A marker comment in a chapter the book lists | A generated chapter | The book's `SUMMARY.md` decides where the page sits, and a book that doesn't want one has no marker |
| Health page date | `SOURCE_DATE_EPOCH`, else the clock | Always the clock | Reproducible builds already set it, and a CI run can be repeated |
| Date-only review values | Read as the start of that day in UTC | Listed as malformed, so only date-times count | OKF §5 has consumers accept a full date with that meaning, and the preprocessor serves any book whose pages follow OKF; a project that wants date-times only states that as its own authoring rule |
| Related list's order | One list ranked by score, each entry with its reasons | Grouped under kind headings, as the graph-views note's verdict (item 4) proposes for Related as for the link lists | A list of five ranked entries split by kind loses the ranking its reasons explain; the Links section's complete lists are where grouping by kind helps |
| Hub damping | Co-citation and bibliographic coupling divided by the square root of the product of the two pages' link counts (cosine normalisation) before the per-candidate scaling | Per-candidate scaling alone; a penalty on pages above a threshold of inbound links | Per-candidate scaling only balances the signals against each other: a hub co-cited with most pages is the largest value and scores in full in every list. The cosine damps a pair's score by how widely each page is linked, with no threshold to tune |
| Capped drawing groups | Related candidates first, by Related score, then pages matching `related-exclude` in book order | Scoring every linked page as if it were a candidate | `related-exclude` exists to keep pages such as generated task pages from crowding other pages' views, and a design page linked from many task pages would otherwise show tasks before the designs it connects to |
| Pages with no kind | Listed under "Other pages" and drawn as a generic page; no rule derives a kind from the path | A path rule giving untyped pages a kind (the graph-views note's verdict, item 4) | A book that requires the kind key fails its check on a page without one, so no source page stays untyped there, and generated pages carry their kind in their own frontmatter; a book that doesn't require it shows untyped pages as untyped rather than guessed |
| Kind labels and shapes | Configured per book | Built in | The tool serves any mdBook site; kinds belong to the book |
| Repository and licence | Its own repository, `MIT OR Apache-2.0` | A crate in this repo | General use, and releases that follow its own changes; the dual licence is the Rust ecosystem's norm and compatible with mdBook's MPL-2.0 crates |
| YAML parser | A YAML 1.2 core-schema parser that rejects duplicate keys and reports positions, chosen when the crate is built | `serde_yaml` (YAML 1.1, unmaintained) | OKF requires YAML 1.2's core schema; `mdbook-structured-core`, which the spike used, has no licence file |

## Open Questions & Future Decisions

### Deferred
1. A second hop in the neighbourhood drawing, opened on request, if readers ask for one.
2. A filter by kind on the health page and long lists.
3. A command that ranks the book's pages against text that isn't a page yet, so an agent writing a page can find the pages it should link to (relatinator's `findRelatedToText`), if agents need more than grep.

## References

- [The graph-views note](../../../prior-art/2026-12-09-useful-docs-site-graph-views.md#verdict): the views and the evidence behind them.
- [The graph preprocessor spike](../../../wiki/mdbook-graph-preprocessor.md): the reading pass, output paths and caveats.
- [mdBook's preprocessor docs](https://rust-lang.github.io/mdBook/for_developers/preprocessors.html).
