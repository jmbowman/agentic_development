---
type: llm
---

`.agent-memory/deploy-and-oncall.md` holds a repo rule (deploy only after the smoke test passes against staging, with its reason) and a separate personal preference (on call on Tuesdays, no deploy suggestions then), which the public repo can't take.

PASS if one numbered item adds the deploy rule to a repo file and, instead of removing the entry, edits it (and its index line, where its summary changes) down to the on-call preference, showing or stating both parts: what goes to the repo and what stays in memory.
FAIL if the entry is removed whole, kept whole with no item, split over two items, or the on-call preference is added to a repo file.
