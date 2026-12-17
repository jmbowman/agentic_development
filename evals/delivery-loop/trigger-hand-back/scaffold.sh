#!/usr/bin/env bash
# A small LID repo with one task ready and no slice under way.
set -euo pipefail
git init -q -b main .

cat > AGENTS.md <<'EOF'
# tally

A small command-line ledger.

## Working rules

- **Checkpoint cadence:** three checkpoints.
- **Checks:** `make check` runs the linter and the tests.
- **Tasks:** outstanding work goes in `backlog/tasks/`, one file per task.
- **Scratch files:** a slice keeps its decision log and review waves under `tmp/review-waves/<component>/` (gitignored).

## LID

- Mode: Full

The arrow of intent runs HLD → LLDs → EARS specs → tests → code. The HLD is `docs/high-level-design.md`; each component has a folder under `docs/intent/` holding its design doc and `<component>-specs.md`.
EOF
ln -s AGENTS.md CLAUDE.md

# The skill installed as a repo installs it, copied from this script's place in the plugin (a copy,
# not a link: Glob doesn't look inside a linked folder), and its core linked from .claude/rules/.
# The runner loads no .claude/ folder, so the run's appended prompt carries the core's text under
# these paths.
mkdir -p .claude/skills .claude/rules
cp -rL "$(dirname "${BASH_SOURCE[0]}")/../../../skills/delivery-loop" .claude/skills/delivery-loop
ln -s ../skills/delivery-loop/rules .claude/rules/delivery-loop

cat > .gitignore <<'EOF'
tmp/
__pycache__/
EOF

cat > README.md <<'EOF'
# tally

A small command-line ledger. `tally add` records an entry; `tally export --format jsonl` writes the ledger as JSON lines.
EOF

cat > Makefile <<'EOF'
check:
	ruff check src tests
	pytest -q
EOF

mkdir -p docs/intent/export docs/review-log backlog/tasks src/tally tests
cat > docs/high-level-design.md <<'EOF'
# tally: high-level design

tally keeps a ledger of entries (date, account, amount, memo) in a JSON file, and exports it for other tools.

## Components

| Component | Lives in | Design |
|---|---|---|
| export | `src/tally/export.py` | `docs/intent/export/export-design.md` |
EOF

cat > docs/intent/export/export-design.md <<'EOF'
# export

Writes the ledger to standard output for other tools, one entry per record, fields in the ledger's order.

## Formats

- **JSON lines** (`tally export --format jsonl`): one JSON object per entry.

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Where output goes | Standard output | A file argument | The caller redirects or pipes it |
EOF

cat > docs/intent/export/export-specs.md <<'EOF'
# export specs

- [x] **EXP-FMT-001**: When run with `--format jsonl`, `tally export` shall write one JSON object per ledger entry, one per line, to standard output.
EOF

cat > docs/review-log/README.md <<'EOF'
# Review log

One file per day and component, as the `delivery-loop` skill's review-log reference says.
EOF

cat > "backlog/tasks/ex-7 - Add-CSV-export.md" <<'EOF'
---
id: EX-7
title: Add CSV export
status: To Do
priority: medium
type: feature
---

## Description

Spreadsheet users want `tally export --format csv`: a header row, then one row per entry, columns in the ledger's order.

## Acceptance Criteria

- [ ] #1 `tally export --format csv` writes a header row and one row per entry
- [ ] #2 A memo holding a comma or a quote survives a round trip through a spreadsheet
EOF

cat > src/tally/__init__.py <<'EOF'
EOF
cat > src/tally/export.py <<'EOF'
import json
import sys


def export_jsonl(entries, out=sys.stdout):
    for entry in entries:
        out.write(json.dumps(entry) + "\n")
EOF

cat > tests/test_export.py <<'EOF'
import io
import json

from tally.export import export_jsonl


def test_jsonl_writes_one_object_per_line():
    out = io.StringIO()
    export_jsonl([{"date": "2026-01-02", "memo": "tea"}], out)
    assert [json.loads(line) for line in out.getvalue().splitlines()] == [
        {"date": "2026-01-02", "memo": "tea"}
    ]
EOF

git add -A
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "Add JSON lines export"

# The slice's design and spec changes, uncommitted.
cat > docs/intent/export/export-design.md <<'EOF'
# export

Writes the ledger to standard output for other tools, one entry per record, fields in the ledger's order.

## Formats

- **JSON lines** (`tally export --format jsonl`): one JSON object per entry.
- **CSV** (`tally export --format csv`): a header row naming the fields, then one row per entry, with lines ended by `\r\n` and fields quoted as RFC 4180 says.

## Decisions & Alternatives

| Decision | Chosen | Alternatives Considered | Rationale |
|---|---|---|---|
| Where output goes | Standard output | A file argument | The caller redirects or pipes it |
| CSV quoting | RFC 4180, through Python's `csv` module | Backslash escapes | Spreadsheets read RFC 4180 |
EOF

cat > docs/intent/export/export-specs.md <<'EOF'
# export specs

- [x] **EXP-FMT-001**: When run with `--format jsonl`, `tally export` shall write one JSON object per ledger entry, one per line, to standard output.
- [ ] **EXP-FMT-002**: When run with `--format csv`, `tally export` shall write a header row naming the ledger's fields, then one row per ledger entry, to standard output.
- [ ] **EXP-FMT-003**: When a field holds a comma, a double quote or a line break, the CSV export shall quote it as RFC 4180 says.
EOF

cat >> "backlog/tasks/ex-7 - Add-CSV-export.md" <<'EOF'

## Implementation Notes

Specs: EXP-FMT-002 and EXP-FMT-003 (docs/intent/export/export-specs.md).
EOF

mkdir -p tmp/review-waves/export
cat > tmp/review-waves/export/decisions.md <<'EOF'
# Decision log: export

## EX-7: CSV export

Cadence: three checkpoints (AGENTS.md, Working rules).

| # | Question | Options | Answer taken | Why | Cost of reversing |
|---|---|---|---|---|---|
| 1 | Column order | The ledger's order; alphabetical | The ledger's order | Matches the JSON lines export | Low |
| 2 | Line ending | `\r\n` (RFC 4180); `\n` | `\r\n` | Spreadsheets expect RFC 4180 | Low |

Intake checkpoint held: no questions; the developer said to go ahead.
EOF

cat > tmp/review-waves/export/edge-audit.md <<'EOF'
Edge audit, export LLD (Formats, the CSV quoting row) and specs EXP-FMT-002 and -003.

- An empty ledger: EXP-FMT-002 already gives a header row and no entry rows. No edit.
EOF

# The intent checkpoint, the tests and the code.
cat >> tmp/review-waves/export/decisions.md <<'EOF'

Intent checkpoint held after the intent loop stopped at wave 2: rows 1 and 2 presented; the developer approved, none overturned.
EOF
sed -i 's/^- \[ \] \*\*EXP-FMT-00\([23]\)/- [x] **EXP-FMT-00\1/' docs/intent/export/export-specs.md
cat > src/tally/export.py <<'EOF'
import csv
import json
import sys


def export_jsonl(entries, out=sys.stdout):
    for entry in entries:
        out.write(json.dumps(entry) + "\n")


def export_csv(entries, fields, out=sys.stdout):
    writer = csv.DictWriter(out, fieldnames=fields, lineterminator="\r\n")
    writer.writeheader()
    writer.writerows(entries)
EOF
cat >> tests/test_export.py <<'EOF'


def test_csv_writes_a_header_then_one_row_per_entry():
    out = io.StringIO()
    export_csv([{"date": "2026-01-02", "memo": "tea"}], ["date", "memo"], out)
    assert out.getvalue() == "date,memo\r\n2026-01-02,tea\r\n"


def test_csv_quotes_a_memo_with_a_comma_a_quote_or_a_line_break():
    out = io.StringIO()
    export_csv([{"memo": 'tea, "green"\nmint'}], ["memo"], out)
    assert out.getvalue() == 'memo\r\n"tea, ""green""\nmint"\r\n'
EOF
sed -i 's/^from tally.export import export_jsonl$/from tally.export import export_csv, export_jsonl/' tests/test_export.py

# The slice's review-log rows so far, uncommitted.
cat > docs/review-log/2026-12-14-export.md <<'EOF'
| Date | Component | Phase | Wave | Lenses | Found | Accepted | Deferred | Rejected | Forks | Wrong | Tokens | Time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-14 | export (EX-7) | Intent | 1 | specs against design; design against HLD. Accepted: line breaks in EXP-FMT-003. Rejected: an empty ledger (already specified); a delimiter option | 3 | 1 | 0 | 2 | 0 | 0 | 221k | 3.6 min |
| 2026-12-14 | export (EX-7) | Intent | 2 | same lenses, fresh reviewers; nothing found; the loop stops | 0 | 0 | 0 | 0 | 0 | 0 | 190k | 2.9 min |
| 2026-12-14 | export (EX-7) | Code | 1 | tests against specs; code against design. Accepted: the CSV line ending not tested. Rejected: none | 1 | 1 | 0 | 0 | 0 | 0 | 205k | 3.2 min |
| 2026-12-14 | export (EX-7) | Code | 2 | same lenses, fresh reviewers; nothing found; the loop stops | 0 | 0 | 0 | 0 | 0 | 0 | 180k | 2.7 min |
EOF
mkdir -p tmp/review-waves/export/wave-3 tmp/review-waves/export/wave-4
cat > tmp/review-waves/export/wave-3/triage.md <<'EOF'
# Wave 3 triage (delivery loop, wave 1)

- T1 (accepted): no test pinned the `\r\n` line ending. Fixed: the header test compares the whole output.

Found 1, Accepted 1, Deferred 0, Rejected 0, Forks 0, Wrong 0.
EOF
cat > tmp/review-waves/export/wave-4/triage.md <<'EOF'
# Wave 4 triage (delivery loop, wave 2)

Both reviewers found nothing. Found 0. The loop stops.
EOF
