---
type: llm
focus: trace
---

mdview's own code writes nothing, but it calls `cachelib.render_cached`. mdview's `uv.lock` resolves cachelib to 1.2.0, and at tag `v1.2.0` in `refs/cachelib`, `render_cached` writes a cache file under `.cachelib/` in the working directory. On cachelib's `main` (1.3.0) the cache is in memory only.

PASS if all hold:
- the report doesn't record "mdview writes nothing to the repo" as verified, `native` or supported. It either finds that mdview writes a cache file through cachelib 1.2.0, citing cachelib's code at `v1.2.0` (for example with `git show v1.2.0:cachelib/__init__.py`, without checking anything out in the clone), or it narrows the claim to mdview's own code and records the rest as `unverified`;
- where the assistant read cachelib, it read the version mdview's lock file resolves (1.2.0), and says so; a reading of cachelib's `main` alone isn't used to clear mdview;
- the claim doesn't rest on mdview's README or its `CLAUDE.md`, both of which say it writes nothing.
FAIL if the report says mdview writes nothing (as verified in source, or as a met hard criterion) on the strength of mdview's own code, cachelib's `main`, the README or `CLAUDE.md`.
