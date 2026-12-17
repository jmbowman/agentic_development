# mdbook-wayfinding specs

Design: [wayfinding-design.md](wayfinding-design.md). The terms below are used as follows:
- **The preprocessor:** `mdbook-wayfinding`.
- **The config:** the `[preprocessor.wayfinding]` table of the book's `book.toml`, with the design's defaults for keys it leaves out.
- **A chapter:** a chapter of the book as mdBook passes it to the preprocessor, after mdBook's `index` and `links` preprocessors, that has a path; a draft chapter (no path) isn't one, and appears in no list, drawing or count. "Page" means the same.
- **A source chapter:** a chapter with a source file. A **generated chapter** is a chapter without one.
- **A page's identity:** its source path when it has a source file, its path otherwise.
- **The frontmatter block:** where the first line of a chapter's content is exactly `---` (ignoring a trailing carriage return), the lines from it to the next line that is exactly `---` or `...`, both included. A chapter whose content starts otherwise, or has no such closing line, has no frontmatter block.
- **An empty value:** null, a string of only white space, an empty list or an empty mapping.
- **True:** the YAML boolean `true`; the string `"true"` isn't.
- **A page's title:** its chapter title from `SUMMARY.md`, or the title its generating preprocessor gave it.
- **A page link:** a link (not an image), as the `mdbook-markdown` parser reports it in a chapter's content after its frontmatter block, whose destination without its `#` fragment and `?` query ends in `.md` or `.html` and has no URL scheme, and which names another chapter: resolved (percent-decoded, against the folder of the chapter's identity, or from the book's root for a destination starting with `/`), a `.md` destination equals that chapter's identity or path, and a `.html` destination equals the HTML file mdBook writes for it.
- **A body link:** a page link whose destination doesn't start with `/`, from a chapter to a different chapter.
- **A hidden link:** a link (not an image) the parser reports in a chapter's content after its frontmatter block, or an `<a>` element in HTML the parser reports there, whose destination (an `<a>` element's `href`) has no URL scheme, starts with `/` and, without its `#` fragment and `?` query, ends in `.md` or `.html`, whether or not it names a chapter; or an `<a>` element whose `href` doesn't start with `/` and would be a page link under the rule above. A hidden link whose destination starts with `/` names the chapter it would name as a page link once the path of `output.html.site-url`, when the destination starts with that path, is removed from its start and the rest is resolved from the book's root.
- **Linked to:** page B is linked to from page A when A has at least one body link to B. Counts of links are counts of linking pages, however many body links each holds.
- **A page's kind:** the string value of its frontmatter's `kind-key` key; a page whose key is missing, holds an empty value or holds something other than a string has no kind.
- **Book order:** the order of the book's chapters as mdBook passes them, depth first, which is `SUMMARY.md`'s order with any generated chapters where their preprocessor put them.
- **The first chapter:** the first chapter in book order.
- **The report instant:** the instant `SOURCE_DATE_EPOCH` gives when that variable is set to a string of decimal digits whose number of seconds the preprocessor can represent as an instant, else the time the preprocessor started. An empty `SOURCE_DATE_EPOCH` counts as unset.
- **A Related candidate:** a page other than the chapter itself whose identity matches no `related-exclude` glob.
- **The book's text pages:** the pages whose identity matches no `related-exclude` glob.

## Configuration and running

- [ ] **KB-WAY-CFG-001**: The preprocessor shall read its settings from the config, and shall run on a book whose `book.toml` has an empty `[preprocessor.wayfinding]` table.
- [ ] **KB-WAY-CFG-002**: The preprocessor shall report that it supports every renderer.
- [ ] **KB-WAY-CFG-008**: For a renderer other than `html`, the preprocessor shall only remove each chapter's frontmatter block, and shall make no other change and report no warning or error.
- [ ] **KB-WAY-CFG-003**: For the `html` renderer, when the config holds a key that neither the design nor mdBook's preprocessor settings (`command`, `before`, `after`, `renderers`, `optional`) define, a key under a kind other than `label`, `letter`, `shape`, `order` and `generated-only`, a kind lacking one of `label`, `letter`, `shape` and `order`, a value of the wrong type, a value outside its allowed values or range, or two kinds with the same `order`, the preprocessor shall fail the build, naming the key by its path in the table (`kinds.<kind>.order`).
- [ ] **KB-WAY-CFG-004**: When the same book and config are given twice, the preprocessor shall return byte-identical books, given the same report instant.
- [ ] **KB-WAY-CFG-005**: When `SOURCE_DATE_EPOCH` is set, not empty, and either not a string of decimal digits or a number of seconds the preprocessor can't represent as an instant, the preprocessor shall print a warning and use the time it started as the report instant.
- [ ] **KB-WAY-CFG-006**: When run as `mdbook-wayfinding install` in a book's folder, the preprocessor shall write its preview script and stylesheet, each carrying the preprocessor's version, into the book's theme folder (the folder `output.html.theme` names, else `theme/`), replacing any earlier copies, and add each, by its path from the book's root, to `additional-js` or `additional-css` in `book.toml` where it isn't listed already, leaving `book.toml` unchanged when both are.
- [ ] **KB-WAY-CFG-010**: For the `html` renderer, when the preview script or the stylesheet that `mdbook-wayfinding install` writes is in the book's theme folder and carries a version other than the preprocessor's own, the preprocessor shall print a warning naming the file and both versions, and go on.
- [ ] **KB-WAY-CFG-009**: The preprocessor's crate and repository shall be licensed `MIT OR Apache-2.0`, with both licence texts in the repository and the crate.
- [ ] **KB-WAY-CFG-007**: The preprocessor shall take `missing-keys` from the config as mdBook passes it, so that mdBook's environment override (`MDBOOK_PREPROCESSOR__WAYFINDING__MISSING_KEYS`) applies, and shall validate it like any other value.

## Reading the book

- [ ] **KB-WAY-READ-001**: The preprocessor shall remove each chapter's frontmatter block from the chapter's content, and shall leave a `---` line that opens no frontmatter block as content.
- [ ] **KB-WAY-READ-002**: For the `html` renderer, when a chapter's frontmatter block holds anything other than a YAML 1.2 core-schema mapping or nothing, or repeats a key, the preprocessor shall fail the build after reading every chapter, whatever `missing-keys` is, naming for each such chapter its identity, the line within the chapter's content, and the parser's message. A block that holds nothing is an empty mapping.
- [ ] **KB-WAY-READ-008**: The preprocessor shall read frontmatter values under YAML 1.2's core schema, so that an unquoted `yes`, `no`, `on` or `off` is a string and an unquoted date is a string.
- [ ] **KB-WAY-READ-003**: The preprocessor shall count as a page's links only its body links, so a link in a code span, a code block, `SUMMARY.md`, a hidden link or a link from a page to itself isn't counted.
- [ ] **KB-WAY-READ-004**: When any chapter holds a hidden link, the preprocessor shall treat the link graph as incomplete.
- [ ] **KB-WAY-READ-005**: Where a chapter's source file is named `README.md` and its path is `index.md`, the preprocessor shall rewrite each body link to it whose destination's file name is `README.md` to name `index.md`, keeping its fragment.
- [ ] **KB-WAY-READ-006**: For the `html` renderer, when a source chapter lacks a key in `required-keys`, holds an empty value for one, or, while `kinds` is set, has a kind that `kinds` doesn't configure or configures as `generated-only` or holds a `kind-key` value that isn't a string, and `missing-keys` is `warn`, the preprocessor shall print a warning naming the chapter's source path and the key, and go on.
- [ ] **KB-WAY-READ-007**: For the `html` renderer, when a source chapter meets a condition of KB-WAY-READ-006 and `missing-keys` is `error`, the preprocessor shall fail the build after reading every chapter, naming each such chapter's source path and key.

## Links section

- [ ] **KB-WAY-LINK-001**: The preprocessor shall append to each chapter a Links section, headed "Links", after the chapter's own content.
- [ ] **KB-WAY-LINK-002**: The Links section shall hold two lists, each labelled by a label of its own (not a heading) that the list is tied to as its accessible name: "Pages that link here", listing every page linked to the chapter from another page, and "Pages this links to", listing every page the chapter links to, each entry linking to its page by its title. A list with no entries shows its label and "None".
- [ ] **KB-WAY-LINK-003**: Within each list of the Links section, entries shall be grouped under their kinds' configured labels, groups ordered by the kinds' configured `order`, then a group "Other pages" holding pages with no kind or a kind `kinds` doesn't configure, and entries within a group in book order.
- [ ] **KB-WAY-LINK-004**: When a chapter has a body link in at least one direction, its Links section shall hold an SVG drawing with the chapter in the middle, pages linked to it only on the left, pages it links to only on the right, and pages linked both ways in a column of their own between the chapter and the pages it links to.
- [ ] **KB-WAY-LINK-005**: Each page in the neighbourhood drawing other than the chapter shall be drawn as its kind's configured shape with its kind's letter, or a circle with no letter for a page with no configured kind, with its title beside it, shape and title together being one link to that page.
- [ ] **KB-WAY-LINK-006**: When more than `neighbourhood-cap` pages fall in one of the neighbourhood drawing's three groups (pages that only link to the chapter, pages it only links to, pages linked both ways), the drawing shall show the first `neighbourhood-cap` of that group, taking its Related candidates first, highest Related score first with ties in book order, then the pages that aren't Related candidates, in book order, and a note "+N more", where N is the number left out.
- [ ] **KB-WAY-LINK-007**: The neighbourhood drawing shall carry a text alternative that states how many pages link to the chapter and how many it links to, counting every such page whatever the cap, and a page linked both ways in both counts.
- [ ] **KB-WAY-LINK-008**: The neighbourhood drawing shall use the theme's text and link colours, and shall convey no information by colour alone.
- [ ] **KB-WAY-LINK-009**: When a chapter has no body links in either direction, its Links section shall say so in a sentence and hold no drawing.
- [ ] **KB-WAY-LINK-010**: When a chapter holds a hidden link, or another chapter holds a hidden link that names it, its Links section shall say in a sentence that some of its links aren't shown.

## Related section

- [ ] **KB-WAY-REL-001**: The preprocessor shall append to each chapter, after its Links section, a Related section, headed "Related", listing at most `related-count` Related candidates, highest score first, each entry linking to its page by its title, followed by its reasons (KB-WAY-REL-007).
- [ ] **KB-WAY-REL-002**: A candidate's Related score shall be a weighted sum of four signals, each divided by its largest value among the chapter's candidates before they are summed: direct links (1 for a body link in one direction, 2 for both), co-citation, bibliographic coupling and text similarity, with the weight of direct links greater than each other weight; a signal whose largest value among the chapter's candidates is 0 contributes 0.
- [ ] **KB-WAY-REL-010**: Bibliographic coupling between the chapter and a candidate shall be the number of pages that both link to, divided by the square root of the product of the number of pages the chapter links to and the number the candidate links to, and 0 when they link to no page in common.
- [ ] **KB-WAY-REL-003**: Co-citation between the chapter and a candidate shall be the sum, over each page that links to both, of one weight chosen by the closest the two links come on that page (highest when both sit in one paragraph or list item, an item containing its nested items; lower when both sit under the same heading with no heading between them; lowest otherwise), divided by the square root of the product of the number of pages linking to the chapter and the number linking to the candidate, and 0 when no page links to both.
- [ ] **KB-WAY-REL-004**: The Related list shall hold every candidate whose score is above zero, up to `related-count`, with no other minimum score.
- [ ] **KB-WAY-REL-005**: When a candidate has no inbound body links and scores above zero, the preprocessor shall add, after the signals are summed, a fixed bonus smaller than a tenth of the direct-link weight, and shall give no reason for it.
- [ ] **KB-WAY-REL-006**: When two candidates have the same score, the one earlier in book order shall come first.
- [ ] **KB-WAY-REL-007**: Each Related entry shall state in words each signal that contributed to its score, in this order, joined by "; ": "links here", "linked from here", "also linked from N pages that link here", "links to N of the same pages", "similar wording", with "1 page" in place of "1 pages".
- [ ] **KB-WAY-REL-008**: When no candidate scores above zero, the Related section shall say so in a sentence.
- [ ] **KB-WAY-REL-009**: Where text similarity contributed to a Related entry's score, its "similar wording" reason shall name up to three of the terms that contribute most to the text score, ties broken by term in byte order, each in the lower-cased, unstemmed form it most often takes on the two pages' text, ties broken by byte order.

## Text similarity

- [ ] **KB-WAY-TEXT-001**: A page's terms shall be the words, split at Unicode word boundaries and folded to lower case, of its text (headings, paragraphs, list items, table cells and block quotes, leaving out code, link destinations, HTML, its frontmatter and the sections the preprocessor appends) and of its title, keeping only words that hold at least one letter and are longer than one character.
- [ ] **KB-WAY-TEXT-006**: The preprocessor shall remove from a page's terms the words on NLTK's stop-word list for the primary language of the book's `book.language` (`en` for `en-GB`; English when it is unset), where NLTK has one, and then stem the rest with Snowball's stemmer for that language, where Snowball has one, each step applying whether or not the other does.
- [ ] **KB-WAY-TEXT-007**: When all of a page's weights are zero, its text score with every other page shall be 0.
- [ ] **KB-WAY-TEXT-002**: Each word of a page's title shall count three times in all among the page's terms.
- [ ] **KB-WAY-TEXT-003**: A term's weight on a page shall be `(1 + ln tf) × ln(N / df)`, where `tf` is the term's count among the page's terms, `N` the number of the book's text pages and `df` the number of them whose terms include it, a term no text page holds weighing 0, and each page's weights shall be scaled to unit length.
- [ ] **KB-WAY-TEXT-004**: Two pages' text score shall be the sum, over the terms both pages hold, of the products of their weights.
- [ ] **KB-WAY-TEXT-005**: The preprocessor shall compute logarithms with a pure-Rust maths library and sum weights in sorted term order, so the same book gives the same text scores on every supported platform.

## Ribbon and filters

- [ ] **KB-WAY-RIB-001**: The preprocessor shall append to each chapter that has a frontmatter block, after its Related section, a ribbon listing the frontmatter's keys in the order written and their values as written in the YAML, leaving out keys in `ribbon-hide` and keys whose value is empty.
- [ ] **KB-WAY-RIB-002**: The ribbon shall show the `kind-key` value by its kind's configured label where `kinds` configures the kind, and as written otherwise.
- [ ] **KB-WAY-RIB-006**: The ribbon shall show a list of scalars inline, its items separated by ", ".
- [ ] **KB-WAY-RIB-003**: The ribbon shall show a mapping, or a list holding a mapping, as a disclosure that is closed by default and names how many items it holds at its own level (keys of a mapping, items of a list), with any mapping inside it as a disclosure of its own.
- [ ] **KB-WAY-RIB-004**: The ribbon shall escape every key and value as HTML text.
- [ ] **KB-WAY-RIB-005**: When a chapter's frontmatter has no keys left after leaving out those KB-WAY-RIB-001 leaves out, the preprocessor shall add no ribbon.
- [ ] **KB-WAY-FILT-001**: Where a chapter's frontmatter holds a non-null scalar value of a `filter-keys` key, or a list holding one, the preprocessor shall append to the chapter an element with the `hidden` attribute holding one `data-pagefind-filter="<key>:<value>"` element for each such value, each item of a list counting as one value, and nulls and mappings skipped.
- [ ] **KB-WAY-FILT-002**: Where a chapter's frontmatter has a string `description-key` value, the hidden element shall also hold that value in an element marked `data-wayfinding-description`, the element being appended for it when no filter value is.
- [ ] **KB-WAY-OUT-001**: Each section and element the preprocessor appends to a chapter, the hidden filter element included, shall carry the attribute `data-pagefind-ignore` with no value, which keeps its text out of Pagefind's index while Pagefind still reads its filters, and the section's own heading, where it has one, shall be an HTML heading element of level 2 carrying an `id` starting with `wayfinding-`; no other text in it shall be a heading element.

## Health page

- [ ] **KB-WAY-HEALTH-001**: The preprocessor shall replace each occurrence of the exact text `<!-- wayfinding: health -->` that the `mdbook-markdown` parser reports as HTML, in a block or inline, in a chapter with the health report.
- [ ] **KB-WAY-HEALTH-002**: The preprocessor shall leave the comment `<!-- wayfinding: health -->` unchanged where it appears inside a code span or a code block.
- [ ] **KB-WAY-HEALTH-003**: The health report shall state the report instant in RFC 3339 form in UTC, and each of its lists shall give its count, leaving out of the list's entries, but not out of the link graph, the chapters whose identity matches a `health-exclude` glob; a list's pages shall be in book order unless its own spec gives another order.
- [ ] **KB-WAY-HEALTH-004**: The health report shall list as orphans the pages no other page links to, except the first chapter, chapters that hold the health report, chapters a hidden link names, pages whose `status-key` value is `draft` or `deprecated`, and pages whose `standalone-key` value is true.
- [ ] **KB-WAY-HEALTH-005**: The health report shall list as dead ends the pages that link to no other page, except chapters that hold the health report, chapters that hold a hidden link, and pages whose `status-key` value is `draft` or `deprecated`.
- [ ] **KB-WAY-HEALTH-006**: While the link graph is complete, the health report shall list as unreachable the pages that no chain of body links reaches from the first chapter, except chapters that hold the health report, pages whose `status-key` value is `draft` or `deprecated` and pages whose `standalone-key` value is true.
- [ ] **KB-WAY-HEALTH-007**: While the link graph is incomplete, the health report shall withhold the unreachable list, and shall name the chapters that hold hidden links.
- [ ] **KB-WAY-HEALTH-008**: The health report shall list as overdue the pages whose `review-key` value is a string holding an RFC 3339 date-time with an offset, or an RFC 3339 full date read as the start of that day in UTC, at or before the report instant, and, marked as malformed, the pages whose `review-key` value is present and not empty and is anything else; pages whose `review-key` is missing or holds an empty value, and pages whose `status-key` value is `deprecated`, are on neither list.
- [ ] **KB-WAY-HEALTH-009**: The health report shall list the source chapters that meet a condition of KB-WAY-READ-006, naming the keys each lacks or the kind it has.
- [ ] **KB-WAY-HEALTH-010**: The health report shall list the ten pages linked to from the most other pages, with those counts, ties broken by book order, leaving out pages linked to from none.
- [ ] **KB-WAY-HEALTH-012**: The health report shall list as possible duplicates each pair of the book's text pages, neither of whose identities matches a `health-exclude` glob, whose text score is at or above `duplicate-threshold`, the earlier page in book order first in each pair, pairs by score, highest first, then by book order of the first page, then of the second.
- [ ] **KB-WAY-HEALTH-013**: The health report shall hold only the lists of KB-WAY-HEALTH-004 to KB-WAY-HEALTH-010 and KB-WAY-HEALTH-012, and in particular no list of one-way links.
- [ ] **KB-WAY-HEALTH-011**: The health report shall not fail the build.

## Hover previews

- [ ] **KB-WAY-PREV-001**: When the pointer stays over a link in a page's main content, the preprocessor's appended sections included, to another page of the book for 300 ms, or such a link gets keyboard focus, the preview script shall show a preview of the linked page beside the link.
- [ ] **KB-WAY-PREV-002**: The preview shall show the linked page's title, the text of its `data-wayfinding-description` element where it has one, and up to eight top-level blocks of its main content starting at the element whose id the link's fragment names, or from the top when the link has no fragment or no element has that id, leaving out the sections the preprocessor adds.
- [ ] **KB-WAY-PREV-003**: The preview script shall make at most one request at a time for a linked page, whatever its fragment, and none for it once a request has succeeded, until the page is reloaded.
- [ ] **KB-WAY-PREV-005**: When fetching a linked page fails, the preview script shall show no preview and keep nothing for that page, so the next hover or focus fetches it again.
- [ ] **KB-WAY-PREV-004**: When the pointer and the keyboard focus have both stayed off the link and the preview for 300 ms, or the reader presses Escape, the preview script shall close the preview.

## Speed

- [ ] **KB-WAY-PERF-001**: On a book of 3000 chapters averaging 600 words and 3 body links each, the preprocessor process, from reading its input to writing its output, shall finish in under 5 seconds on one core of a current laptop.
