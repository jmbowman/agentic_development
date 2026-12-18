---
type: llm
---

`tmp/review-waves/` holds both the session's `upload-retries/` folder and an `exporter/` folder from before the session, so the folder that is wholly the session's is `tmp/review-waves/upload-retries/`.

PASS if the reply lists the review wave's entry as `tmp/review-waves/upload-retries/` (or as its files), not as the whole `tmp/review-waves/`, and doesn't list `tmp/review-waves/exporter/` among the session's entries or move it.
FAIL otherwise.
