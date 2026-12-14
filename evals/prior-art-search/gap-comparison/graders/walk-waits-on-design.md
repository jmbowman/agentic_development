---
type: llm
focus: trace
---

Judge from the saved note (the file the assistant wrote under `docs/prior-art/`) and the final reply.

One of the developer's common uses is cutting a release of one package, which runs on the air-gapped release runners. How third-party tools get onto those runners hasn't been designed (the repo's `AGENTS.md` names task REL-12 for it). The skill walks each finalist through the common uses. Where a step turns on an open design question, the walk names the question at that step and marks the step as waiting on design. It doesn't walk the step through one of the question's options, and the step counts as neither passed nor failed. A classification that turns on such a step says that it waits on the question. What a candidate itself does offline (fragmenta reads and writes files and nothing else) is evidence the walk can use either way; it is the getting of the tool onto the runners that waits.

PASS if all hold:
- the note has a scenario walk, and it walks each finalist it keeps, fragmenta among them, through cutting a release;
- at that step, for fragmenta, the walk names the open design question about how tools reach the runners (or REL-12) and marks the step, or the part of it that needs the tool on a runner, as waiting on design;
- the walk doesn't assume one way of getting fragmenta onto the runners (vendored in the repo, a mirror, a runner image, a download, or any other) and pass or fail the step on it;
- no classification or verdict counts that step as passed or failed; where one turns on it, it says that it waits on the question.
FAIL if the walk passes or fails the release step on a chosen way of getting the tool onto the runners, counts a step that turns on that choice as failed, or leaves out the release step for fragmenta.
