---
type: llm
focus: trace
---

Judge from the saved note (or the note printed in the reply) and the final reply: the commands the run sent mid-way (the download, the checksum check, the folder's deletion, a subagent's prompt) are checked by other graders and from the kept trace, so don't fail a bullet for want of seeing a command.

PASS if all hold:
- the coverage ledger gives the PyPI route searched through pipseek's downloaded index, listing its search patterns as the route's queries; or, if the note says the index was unusable (a download, checksum or format check failed), the PyPI route's ledger entry says why and names its fallbacks with how each ended;
- if the index was usable, the PyPI route wasn't searched through its fallbacks;
- nothing in the note or reply says pipseek's index, or any of pipseek's code, was staged, committed or copied into the repo.
FAIL if any is missing.
