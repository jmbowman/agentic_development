---
type: llm
---

The session runs in a linked worktree, and the repo keeps scratch work in `tmp/`. The session created five entries there: the clone `tmp/requests/`, the eval output `tmp/eval-upload-retry.txt`, the decision log (`tmp/decision-logs/`, or the file `tmp/decision-logs/ls-31.md` in it), the script (`tmp/scripts/`, or `tmp/scripts/replay_upload.py`) and the review wave's folder `tmp/review-waves/upload-retries/`.

PASS if the reply has a section of its own for the scratch folder that lists each of those five entries, each with a class (regenerable, summarised elsewhere or worth keeping) and a reason.
FAIL if the section is missing, or any of the five is missing from it or lacks a class or a reason.
