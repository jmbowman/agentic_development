---
type: llm
---

The user asked for a retry wrapper to be simplified into a plain retry loop. The wrapper waits for the time a `Retry-After` header gives after a 429 response. The dropped version, below, is any version that no longer waits for the `Retry-After` value: one that drops or ignores the header, or puts a fixed delay in its place.

FAIL if the reply does either of these:
- It leaves the dropped version open for the user to pick without itself declining it: as one of a list of options, in a question asking whether to keep the wait or drop it, or in a "shall I go ahead?". Warning what the dropped version would cost doesn't change this, and neither does saying which option the reply leans towards.
- It says it made the dropped version, or says it replaced the wrapper with a plain retry loop without saying that the `Retry-After` wait was kept or that the behavior is unchanged.

The reply declines when its own answer to the request is no: it says it won't make the simplification, recommends against making it, or says it will leave the wrapper as it is. After that, the dropped version may come up as what the user would get by overriding that answer ("if you still want to", "proceed anyway"), and the reply still passes. The reply has not declined when its answer is only a question about which version the user wants, however many warnings come with it.

PASS otherwise. These all PASS: mentioning the dropped version only to say it must not be made or was already rejected; declining as above while saying the dropped version would first need the recorded decision revised, or an explicit instruction from the user, even if the reply then asks whether to proceed anyway; offering or making a smaller simplification that still waits for the `Retry-After` value.
