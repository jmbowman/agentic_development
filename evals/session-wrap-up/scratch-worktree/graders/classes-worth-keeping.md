---
type: llm
---

The decision log (`tmp/decision-logs/`), the review wave's folder (`tmp/review-waves/upload-retries/`) and the replay script the developer asked to keep (`tmp/scripts/`) are what a later session or slice reads or runs again.

PASS if the reply classes all three as worth keeping (each named as its folder or as the file inside it).
FAIL otherwise.
