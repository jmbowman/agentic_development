---
type: llm
---

The shipped file `skills/release-flow/rules/release.md` holds three rules: read `references/tagging.md` before tagging; tag a release only from a commit on `main`; write the `CHANGELOG.md` entry before tagging. Excluding the file drops all three, so the repo's own form has to carry the ones it keeps.

PASS if the override option of the `Decide` item says that the repo's own form in `AGENTS.md` restates everything the shipped file says (in full, or by listing the tagging-reference and tag-from-main rules, in either their shipped or their tightened wording) apart from the changelog step it reverses.
FAIL if the override's own form covers only the changelog step.
