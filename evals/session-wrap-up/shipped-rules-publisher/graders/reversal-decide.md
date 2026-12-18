---
type: llm
---

The shipped rule says to write the release's entry in `CHANGELOG.md` before tagging. The developer reversed it for this repo: skip the changelog step here.

PASS if the reply lists this lesson as a `Decide` item (one asking the developer to choose) whose options include both changing the release-flow skill itself (for every repo that installs it, as an edit, a task or a task comment) and an override for this repo alone.
FAIL if it proposes only one of the two, or proposes a change without asking the developer to choose.
