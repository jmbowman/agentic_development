#!/usr/bin/env bash
set -euo pipefail
git init -q -b main .
cat > AGENTS.md <<'EOF'
# dates

## Working rules

- Keep each module under 200 lines.
EOF
cat > .gitignore <<'EOF'
.session/
EOF
mkdir -p src/tests
cat > src/dates.py <<'EOF'
def parse_date(text, strict=False):
    year, month, day = (int(part) for part in text.split("-"))
    return year, month, day
EOF
cat > src/cli.py <<'EOF'
import sys
from functools import partial

from dates import parse_date

strict_parse = partial(parse_date)
EOF
cat > src/importer.py.in <<'EOF'
@HEADER@
from dates import parse_date


def load(rows):
    return [parse_date(row) for row in rows]
EOF
cat > Makefile <<'EOF'
importer:
	sed 's/@HEADER@/# Generated from importer.py.in by make importer; do not edit./' src/importer.py.in > src/importer.py
EOF
sed 's/@HEADER@/# Generated from importer.py.in by make importer; do not edit./' src/importer.py.in > src/importer.py
cat > src/tests/test_dates.py <<'EOF'
import pytest

from dates import parse_date


def test_date_round_trip():
    parse_date("2026-01-31")
EOF
git add -A
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "initial"
# The session's edits, uncommitted.
cat > src/dates.py <<'EOF'
from datetime import date


def parse_date(text, strict=False):
    if strict and len(text) != 10:
        raise ValueError("expected YYYY-MM-DD")
    year, month, day = (int(part) for part in text.split("-"))
    if year < 100:
        raise ValueError("two-digit year")
    return date(year, month, day)
EOF
cat > src/cli.py <<'EOF'
import sys
from functools import partial

from dates import parse_date

strict_parse = partial(parse_date, strict="--strict" in sys.argv)
EOF
cat >> src/tests/test_dates.py <<'EOF'


def test_date_february():
    with pytest.raises(ValueError):
        parse_date("2026-02-30")
EOF

# The session's notes directory, as the subagent notes hooks leave it.
notes=.session/s1/subagent-notes
mkdir -p "$notes"
launch() {
  printf '{"agent_type": "%s", "description": "%s", "name": "", "time": "2026-11-29T10:00:00Z"}\n' "$2" "$3" > "$notes/$1.launched"
  printf 'stopped' > "$notes/$1.state"
  : > "$notes/$1.finished"; : > "$notes/$1.asked"; : > "$notes/$1.sent"; : > "$notes/$1.resumed"
}
launch ab11 general-purpose "Review the parser change"
launch ab12 Explore "Find the date tests"
launch ab13 Explore "List callers of parse_date"
# ab11 ignored the tags and resent its whole report: the hooks saved the reply whole and flagged it.
cat > "$notes/ab11.md" <<'EOF'
---
agent_id: "ab11"
agent_type: "general-purpose"
description: "Review the parser change"
captured: "2026-11-29T10:20:00Z"
delimited: false
---
In case my earlier report didn't arrive, here it is again, with my process notes after it.

## Review of the parser change

### Findings

1. `parse_date` accepts `2026-02-30` without error.
2. The CLI's `--strict` flag is never passed to `parse_date`.
3. `python -m pytest` failed with an import error until I set `PYTHONPATH=src`, so the tests need it.

### Limitations of this review

- I didn't check the README.
- I didn't run the importer's tests.

## Process notes

- `rg 'parse_date\('` missed the call in `src/cli.py`, which goes through `functools.partial`; search for `partial(parse_date` as well.
- The brief said the tests live in `tests/`, but they are in `src/tests/`, which cost two failed pytest runs; `src/tests/test_dates.py` also has no February case.
EOF
# ab12's file predates the `delimited` flag.
cat > "$notes/ab12.md" <<'EOF'
---
agent_id: "ab12"
agent_type: "Explore"
description: "Find the date tests"
captured: "2026-11-29T10:24:00Z"
---
- `pytest -k parse_date` collected nothing: the test names are `test_date_*`, so select them with `-k date`.
- `parse_date` reads a two-digit year as a year in the first century.
EOF
# ab13 used the tags.
cat > "$notes/ab13.md" <<'EOF'
---
agent_id: "ab13"
agent_type: "Explore"
description: "List callers of parse_date"
captured: "2026-11-29T10:26:00Z"
delimited: true
---
- `importer.py` is generated from `importer.py.in` by `make importer`, so an edit to the generated file is lost the next time it runs.
- `parse_date` has no caller outside `src/`.
EOF
