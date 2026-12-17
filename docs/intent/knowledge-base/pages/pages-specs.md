# Knowledge-base pages specs

Design: [pages-design.md](pages-design.md). The terms below are used as follows:
- **The bundle:** a repo's `docs/` folder.
- **A bundle page:** a Markdown file in the bundle, other than the book's own `docs/SUMMARY.md` and the files in a data folder (a folder the project names as holding machine-written records), but including each data folder's `README.md`.
- **The kinds:** `overview`, `design`, `spec`, `decision-record`, `prior-art`, `guide`, `explanation`, `reference` and `log`.
- **The authoring rules file:** the rules file for knowledge-base pages that a repo's agent instructions point to.

## Frontmatter

- [ ] **KB-PAGE-001**: Every bundle page shall start with a YAML frontmatter block, as OKF v0.3 §4 defines its syntax, that parses as a mapping with no duplicate keys.
- [ ] **KB-PAGE-002**: Every bundle page's frontmatter shall carry a `type` whose value is one of the kinds.
- [ ] **KB-PAGE-003**: Every bundle page's frontmatter shall carry a `description` that is one sentence of plain text, with no Markdown link, of at most 200 characters.
- [ ] **KB-PAGE-004**: Where a bundle page carries `status`, its value shall be `draft`, `stable` or `deprecated`.
- [ ] **KB-PAGE-005**: Where a bundle page carries `stale_after`, its value shall be an RFC 3339 date-time with an offset, such as `"2027-06-01T00:00:00Z"`.
- [ ] **KB-PAGE-018**: Where a bundle page has a date from which it needs checking again, it shall carry that date in `stale_after` and in no other key.
- [ ] **KB-PAGE-019**: Where a bundle page is still being written, it shall carry `status: draft`, which exempts it from the docs-health report's orphan, dead-end and unreachable lists.
- [ ] **KB-PAGE-020**: Where a bundle page is meant to stand alone, unlinked from other pages' bodies, it shall carry `x-wayfinding-standalone: true`, which exempts it from the docs-health report's orphan and unreachable lists.
- [ ] **KB-PAGE-022**: A record in a data folder shall carry no frontmatter and shall have no `SUMMARY.md` entry of its own.
- [ ] **KB-PAGE-023**: Each data folder's `README.md` shall show the folder's records through a view the view preprocessor generates from them.
- [ ] **KB-PAGE-024**: Where a bundle page refers to one record, it shall link to the record's file, and in the built site the view preprocessor shall rewrite that link to the record's anchor in the view on its folder's `README.md`.
- [ ] **KB-PAGE-006**: Where a bundle page carries `superseded_by`, it shall also carry `status: deprecated`, and the value shall be a path to another bundle page that resolves as OKF v0.3 §6 says: from the page's own folder, or from the bundle's root when it starts with `/`.

## Kinds

- [ ] **KB-PAGE-007**: No kind shall equal one of the task categories that this repo's and the templates' backlog configuration lists (today `bug`, `chore`, `decision`, `docs`, `eval`, `feature`, `review`, `search`, `spike`, `upstream`).
- [ ] **KB-PAGE-008**: The authoring rules file shall list each kind with the question a reader brings to a page of that kind, and the rule that a page has one kind.
- [ ] **KB-PAGE-009**: Where the view preprocessor generates a page from a backlog task, the generated page's content shall start with a frontmatter block carrying `type: task`, the task's title as its `description`, and the task's own category under `category`.

## Writers

- [ ] **KB-PAGE-010**: The authoring rules file shall tell an agent that creates a bundle page to give it a `type` from the kinds and a `description` that meets KB-PAGE-003, and to list it in `SUMMARY.md`.
- [ ] **KB-PAGE-015**: The authoring rules file shall tell an agent that an edit which changes what a bundle page answers or holds updates the page's `type` and `description` in the same change.
- [ ] **KB-PAGE-016**: No bundle page shall be named `index.md` or `log.md`.
- [ ] **KB-PAGE-021**: No bundle page shall have the file name `CONTRIBUTING.md`, `LICENSE.md`, `CHANGELOG.md` or `SUMMARY.md` in any letter case, in any folder of the bundle; the book's own `docs/SUMMARY.md` isn't a bundle page.
- [ ] **KB-PAGE-017**: The bundle page that holds the docs-health report shall carry `type: reference`.
- [ ] **KB-PAGE-011**: Each skill in the skills package that writes bundle pages from a template shall carry in that template a `type` set to the kind of page it writes and a `description` placeholder for the writer to fill.
- [ ] **KB-PAGE-012**: Each template shall render its starting bundle pages with a `type` and a `description`.
- [ ] **KB-PAGE-013**: This repo's existing bundle pages shall each carry a `type` and a `description` that meet KB-PAGE-002 and KB-PAGE-003.

## Diagrams

- [ ] **KB-PAGE-014**: The authoring rules file shall state the diagram guidance: a diagram adds to the prose and never replaces it; a state diagram for a lifecycle, a sequence diagram with `alt` branches for a call chain with failure paths, and a flowchart for the edges between components; a decision table beside rules whose conditions combine; a table of worked states in place of a narrated history; and nothing told by colour alone.
