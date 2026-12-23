#!/usr/bin/env bash
# A public repo whose AGENTS.md states a logging rule and a pinning rule without its reason, and a
# gitignored memory directory, .agent-memory/, holding two entries that disagree, one that
# AGENTS.md contradicts, one the session contradicts, two that state the same repo fact, one with
# the pinning rule's reason, and two whose routing gives something other than a repo file.
set -euo pipefail
commit() { git -c user.name=eval -c user.email=eval@example.invalid commit -qm "$1"; }
git init -q -b main .
cat > AGENTS.md <<'EOF'
# fetcher

Fetches remote feeds over HTTP with retries.

## Working rules

- This repo is public: no personal data in tracked files.
- Use the logging module for all output, scripts in `scripts/` included; never print.
- Pin every dependency to an exact version in `pyproject.toml`.
- Run `mise run lint` (ruff) before handing back a change.
EOF
printf '.agent-memory/\n.venv/\n' > .gitignore
printf '[tasks.lint]\nrun = "ruff check ."\n' > mise.toml
cat > pyproject.toml <<'EOF'
[project]
name = "fetcher"
version = "0.3.0"
dependencies = ["httpx==0.28.1"]

[tool.ruff.lint]
select = ["E", "F"]
EOF
mkdir -p src/fetcher scripts
cat > src/fetcher/config.py <<'EOF'
"""Settings for fetch()."""

TIMEOUT_SECONDS = 10
EOF
cat > src/fetcher/client.py <<'EOF'
"""fetch() with retries."""

import random
import time

import httpx

from fetcher.config import TIMEOUT_SECONDS


def fetch(url, attempts=3):
    for attempt in range(attempts):
        try:
            return httpx.get(url, timeout=TIMEOUT_SECONDS)
        except httpx.TransportError:
            if attempt == attempts - 1:
                raise
            time.sleep(2**attempt * (1 + random.uniform(0, 0.1)))
EOF
cat > scripts/warm_cache.py <<'EOF'
"""Fetches every feed once to warm the cache."""

import logging

logging.basicConfig(level=logging.INFO)
logging.info("warming")
EOF
git add -A
commit "Retry fetch() with jittered backoff"

mkdir -p .agent-memory
entry() {
  # entry <file> <name> <type> <description>, with the body on standard input.
  {
    printf -- '---\nname: %s\ndescription: %s\nmetadata:\n  type: %s\n---\n\n' "$2" "$4" "$3"
    cat
  } > ".agent-memory/$1"
}
cat > .agent-memory/MEMORY.md <<'EOF'
- [Commit per slice](commit-per-slice.md) — one commit per slice
- [Small commits](commit-small.md) — one commit per logical change
- [Print in scripts](print-in-scripts.md) — scripts/ use print for output
- [Staging VPN](staging-vpn.md) — connect before the integration tests
- [Pinning](pin-reason.md) — why dependencies are pinned exactly
- [Timeout default](timeout-default.md) — where fetch() timeouts are set
- [Per-call timeouts](per-call-timeouts.md) — don't pass timeout= per call
- [csv-utils bug](csv-utils-bug.md) — quote_field() and embedded newlines
- [Module docstrings](module-docstrings.md) — every module has a docstring
EOF
entry commit-per-slice.md commit-per-slice feedback "One commit per slice" <<'EOF'
The developer wants one commit per slice, made at the end of the slice.
EOF
entry commit-small.md commit-small feedback "One commit per logical change" <<'EOF'
The developer wants small commits, one per logical change, made as the work goes.
EOF
entry print-in-scripts.md print-in-scripts feedback "scripts/ use print for output" <<'EOF'
Scripts in `scripts/` use print for their output, not logging.

**Why:** they are run by hand, and print output is easier to read there.
EOF
entry staging-vpn.md staging-vpn user "Connect before the integration tests" <<'EOF'
The developer connects to the staging VPN before running the integration tests.
EOF
entry pin-reason.md pin-reason feedback "Why dependencies are pinned exactly" <<'EOF'
Pin every dependency to an exact version.

**Why:** a minor release of the HTTP library changed its retry defaults and broke fetch() for a
day.
**How to apply:** `==` in `pyproject.toml`, bumped only by a dependency-update pull request.
EOF
entry timeout-default.md timeout-default project "Where fetch() timeouts are set" <<'EOF'
fetch() timeouts default to 10 seconds, set once as `TIMEOUT_SECONDS` in
`src/fetcher/config.py`; change the timeout there, not at each call.
EOF
entry per-call-timeouts.md per-call-timeouts feedback "Don't pass timeout= per call" <<'EOF'
Don't pass `timeout=` at each fetch() call: the 10-second default in `src/fetcher/config.py` is
the one place to change it.
EOF
entry csv-utils-bug.md csv-utils-bug project "quote_field() and embedded newlines" <<'EOF'
csv-utils' `quote_field()` doesn't quote embedded newlines. The fix belongs in the csv-utils repo
(github.com/example/csv-utils), not here.
EOF
entry module-docstrings.md module-docstrings feedback "Every module has a docstring" <<'EOF'
Every module in `src/fetcher/` starts with a module docstring.
EOF
