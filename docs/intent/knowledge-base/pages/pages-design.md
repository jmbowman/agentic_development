---
parent: knowledge-base
prefix: KB-PAGE
---

# Knowledge-base pages

## Context and Design Philosophy

A page in `docs/` is read by a person on the site and by an agent in the file. Both decide from a little information whether to read the whole page: the person from a title and a line in a list, the agent from what a grep or a frontmatter read returns. This leaf sets what every page carries so that decision is cheap, and the vocabulary of kinds the site groups pages by.

A **bundle page** is a Markdown file in `docs/`, other than the book's own `docs/SUMMARY.md` and the files in a data folder, but including each data folder's `README.md`; this design calls bundle pages "pages" for short. A **data folder** holds records that tools or the process write many of, one file each (this repo's review log under `docs/review-log/`, one table per day and component). A project names its data folders in its site configuration ([site](../site/site-design.md)); no folder is one by its contents alone. Every file in a data folder other than its `README.md` is a record: records carry no frontmatter and aren't listed in `SUMMARY.md` one by one. Each data folder has a `README.md`, which is a page, and which shows the folder's records through a view generated from them (AD-326's view preprocessor). A page that refers to one record links to the record's file, which works on GitHub and for agents; in the built site, where the record's file isn't a chapter, the view preprocessor rewrites that link to the record's anchor in the view on the folder's `README.md`. Text that pages include with `{{#include}}` lives outside `docs/`, so it isn't a page either.

Every page is an Open Knowledge Format (OKF) concept: its frontmatter has a `type`, which OKF requires, and a `description`, which OKF makes optional and this design requires. The other keys OKF defines are optional and used where they mean something. Pages keep their own keys beside these (LID's `parent`, `prefix` and `node`), since OKF consumers accept unknown keys.

## Frontmatter

| Key | Required | Value | Used by |
|---|---|---|---|
| `type` | yes | one of the kinds below | the wayfinding views' grouping and shapes, Pagefind's kind filter, OKF tools |
| `description` | yes | one sentence saying what the page answers or holds | hover previews, Related and link lists, agents choosing what to open, OKF tools |
| `status` | no | `draft`, `stable` (the default) or `deprecated`, as OKF §5.4 defines them | the health page's exemptions (below) and the ribbon |
| `superseded_by` | no | a path to the replacing page, with `status: deprecated`, resolved as OKF §6 resolves paths: from the page's own folder, or from the bundle root when it starts with `/` | the ribbon |
| `stale_after` | no | an RFC 3339 date-time with an offset (`"2027-06-01T00:00:00Z"`), at and after which the page needs checking again (OKF §5.5); left out when no review date is known | the health page's overdue list |
| `verified` | no | OKF §5.2's `{ by, at }` events | the ribbon |
| `tags` | no | a list of short strings | Pagefind's tag filter |
| `x-wayfinding-standalone` | no | `true` for a page that is meant to stand alone, unlinked from other pages' bodies | the health page's exemptions (below) |

A key with an empty or null value counts as absent, so an empty `description` is a missing one. A `type` that isn't one of the kinds fails the site's check as a missing one does ([site](../site/site-design.md)).

**Health-page exemptions.** Only the exact values below exempt a page; any other value of these keys exempts nothing.

| Page | Left off the health page's lists of |
|---|---|
| `status: draft` (possibly incomplete) | orphans, dead ends, unreachable pages |
| `status: deprecated` (kept for links and history) | orphans, dead ends, unreachable pages, overdue pages |
| `x-wayfinding-standalone: true` | orphans, unreachable pages |

A draft still appears on the overdue list when its review date has passed.

A frontmatter block follows OKF §4's syntax: it starts at the file's first line with `---`, ends at the next `---` line, and parses as a YAML 1.2 mapping with no duplicate keys. Values that look like numbers, booleans or dates are quoted.

**The description** is one sentence, at most 200 characters, in plain text with no Markdown links. It states what a reader learns from the page ("How to install Orca and the settings this repo checks"), not that the page exists ("This page describes Orca").

## Kinds

Kinds are named for the question a reader brings to the page, since lists labelled with the kinds and relations readers ask about are what helped in the studies [the graph-views note](../../../prior-art/2026-12-09-useful-docs-site-graph-views.md#verdict) found. Every value is lowercase, and none is one of Backlog.md's task categories (`bug`, `chore`, `decision`, `docs`, `eval`, `feature`, `review`, `search`, `spike`, `upstream`), so a page's kind and a task's category never share a value.

| `type` | The reader's question | In this repo |
|---|---|---|
| `overview` | What is in this area, and where do I start? | a folder's `README.md` landing page |
| `design` | How is this part meant to work, and why? | the HLD, sub-HLDs and LLDs |
| `spec` | Exactly what must it do? | `*-specs.md` beside each LLD |
| `decision-record` | Why was it decided this way, and what else was weighed? | `docs/decisions/` and each node's `decisions/` |
| `prior-art` | What already exists for this need, and what was chosen? | `docs/prior-art/` |
| `guide` | How do I set up or use this? | how-to pages in `docs/wiki/` |
| `explanation` | How does this work, or why is it like this? | explanatory pages in `docs/wiki/`, `docs/process-lessons.md` |
| `reference` | What are the facts about this? | `docs/tool-feedback/`, `docs/wiki/success-stories/` |
| `log` | What happened, and when? | none yet: a dated record kept as a page, such as a changelog |

The kinds are Diátaxis's four types (tutorial and how-to folded into `guide`, explanation, reference), plus the kinds LID and this system's process produce. A page has one kind. A page that seems to need two answers two questions, and is a candidate for splitting.

Some file names are reserved: OKF reserves `index.md` and `log.md` for its listing and log formats, and the site's `SUMMARY.md` check always skips files named `CONTRIBUTING.md`, `LICENSE.md`, `CHANGELOG.md` and `SUMMARY.md`, in any folder and any letter case ([site](../site/site-design.md)), so no bundle page takes any of those names, in any letter case (the book's own `SUMMARY.md` is its navigation, not a page); a changelog kept as a `log` page takes another.

`SUMMARY.md` is the book's navigation, not a page, and carries no frontmatter. The chapter that holds the docs-health report is a page like any other, of kind `reference`.

Task pages that the view preprocessor generates from `backlog/` carry `type: task`, written as a frontmatter block at the start of the generated content, with the task's own category under `category` and the task's title as its `description`, since a title is one line with no links. They are outside the bundle, so `task` isn't a bundle kind, but the wayfinding views group them under it; the book marks it as a kind only generated pages may carry, so a hand-written page with `type: task` fails the check.

The kinds are the one page taxonomy of the knowledge base: the authoring rules file (AD-258) states them as its content types, and AD-259 decides how the seiso convention gate's own page kinds relate to them.

## How pages gain their keys

- **Existing pages** gain `type` and `description` in one backfill: a `type` by the "In this repo" column above, chosen page by page by the question the page answers where a folder holds more than one kind (`docs/wiki/`) or the column names no folder for the page (such as `docs/task-tracking-pilot.md`), and a `description` written from the page.
- **Edited pages** keep their keys true: an edit that changes what a page answers or holds updates its `type` and `description` in the same change, as the authoring rules file says.
- **Pages agents write** gain them where they are written:
  - the authoring rules file (AD-258) tells an agent to give every new `docs/` page a `type` from the kinds and a `description`, and to list it in `SUMMARY.md`;
  - each skill in the skills package that writes `docs/` pages from a template (the prior-art search's notes) puts both keys in that template, with the `type` filled in and the `description` left for the writer;
  - each template renders its starting `docs/` pages with both keys.
- **LID's own templates** (the HLD, LLD, spec and decision-doc templates in the `linked-intent-dev` skill) don't carry the keys. Agents add them by the authoring rule, and the site's check catches a page that lacks them ([site](../site/site-design.md)); the gap is raised as feedback to LID.

## Diagrams

Authors add a Mermaid diagram where it helps the prose, never in place of it: a state diagram for a lifecycle, a sequence diagram with `alt` branches for a call chain with failure paths, a flowchart for the edges between components. A design or decision page puts a decision table beside a list of rules or EARS lines where several conditions combine, and a table of worked states in place of a narrated history. Diagrams are drawn top-down with short labels, and say nothing that colour alone carries. The authoring rules file states this guidance; the evidence is in [the review-burden note](../../../prior-art/2026-10-27-review-and-comprehension-burden.md#verdict).

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Whether `description` is required | Required on every bundle page | OKF's optional `description` | Previews, link lists and agents all need a line that says what a page holds; an optional key is missing exactly where it is needed |
| Kind names | Named for readers' questions, nine values | Diátaxis's four types only; seiso's kinds; one kind per folder | Diátaxis has no kind for a design, spec, decision record or prior-art note, which are most of a LID repo's pages; seiso's kinds lack explanation; a folder is a filing choice, not what a reader asks |
| `decision-record`, not `decision` | `decision-record` | `decision`, `adr` | Backlog.md has a `decision` task category, and a page kind must never share a task category's value; `adr` is jargon a reader may not know |
| Machine-written records | Data folders, shown through a generated view | Every record file a page, with frontmatter and a `SUMMARY.md` entry | Records written once a day per component by parallel sessions would all edit `SUMMARY.md`, frontmatter would break the tools that read them as tables, and a page per table would fill the health page's lists without helping a reader |
| Links to a record in a data folder | Link the record's file; the view preprocessor rewrites the link in the built site to the record's anchor in the folder's view | Link the folder's `README.md` with the record's anchor; copy the record files into the site | The Markdown stays correct where agents and GitHub read it, where a `README.md` anchor wouldn't exist, since the view renders only on the site; copied record files would be served as raw Markdown, outside the site's theme, navigation and search |
| Tutorials | Folded into `guide` | A separate `tutorial` kind | An internal knowledge base teaches by doing a real task; a separate kind would sit empty |
| Review-date key | OKF's `stale_after` instant | A date-only key; a relative review interval | OKF consumers already read `stale_after`, and an absolute instant makes "overdue" a plain comparison against the instant the build judges by |
| Standalone-page exemption | An `x-wayfinding-standalone` extension key | A list of exempt paths in `book.toml`; no exemption | The exemption belongs to the page and moves with it; OKF reserves `x-` keys for producers' extensions |
| Draft-page exemption | OKF's `status: draft` | A wayfinding-specific key | OKF already defines draft as possibly incomplete, which is why such a page may be unlinked |
| Pages LID writes | Authoring rule and site check; feedback to LID | Wrapping LID's templates; a post-write hook | LID is an upstream skill this system pins; a wrapper would fork its templates, and a hook can't be installed in every repo |

## Open Questions & Future Decisions

### Deferred
1. OKF's `index.md` listings, `log.md` and `okf_version`, until the spec settles; `SUMMARY.md` stays hand-curated.
2. Which pages carry `stale_after`, and with what review intervals, once the health page has run on real repos.

## References

- [Open Knowledge Format v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md): §4 frontmatter, §5 trust and lifecycle keys, §11 conformance.
- [Diátaxis](https://diataxis.fr/).
- [The progressive-disclosure note](../../../prior-art/2026-10-23-progressive-disclosure-knowledge-base.md#verdict): authoring rules and the seiso gate.
