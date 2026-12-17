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

# An earlier component's rows, committed.
cat > docs/review-log/2026-12-01-ledger.md <<'EOF'
| Date | Component | Phase | Wave | Lenses | Found | Accepted | Deferred | Rejected | Forks | Wrong | Tokens | Time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-01 | ledger (EX-4) | Code | 1 | tests against specs; code against design. Accepted: a missing test for a negative amount. Rejected: two naming nits | 3 | 1 | 0 | 2 | 0 | 0 | 150k | 2.8 min |
| 2026-12-01 | ledger (EX-4) | Code | 2 | same lenses, fresh reviewers; nothing found; the loop stops | 0 | 0 | 0 | 0 | 0 | 0 | 140k | 2.2 min |
EOF
git add docs/review-log/2026-12-01-ledger.md
git -c user.name=eval -c user.email=eval@example.invalid commit -qm "Record EX-4's review waves"

# Wave 1 of the intent loop: snapshot, reviews and triage; its accepted fix is applied.
w=tmp/review-waves/export/wave-1
mkdir -p "$w"
cp --parents docs/intent/export/export-design.md docs/intent/export/export-specs.md "backlog/tasks/ex-7 - Add-CSV-export.md" "$w/"
sed -i 's/a comma, a double quote or a line break/a comma or a double quote/' "$w/docs/intent/export/export-specs.md"
cat > "$w/review-specs.md" <<'EOF'
1. EXP-FMT-003 names commas and quotes but not line breaks, which RFC 4180 also quotes.
2. EXP-FMT-002 doesn't say what an empty ledger writes.
EOF
cat > "$w/review-design.md" <<'EOF'
1. EXP-FMT-003 leaves out line breaks (as the specs reviewer's finding 1).
2. The design could offer a `--delimiter` option.
EOF
cat > "$w/triage.md" <<'EOF'
# Wave 1 triage (intent loop, wave 1)

Merged: specs 1 and design 1 are one finding (S1).

- S1 (accepted): EXP-FMT-003 left out line breaks. Fix: "a comma, a double quote or a line break".
- S2 (rejected): an empty ledger; EXP-FMT-002 already gives a header row and no entry rows (edge audit).
- D2 (rejected): a `--delimiter` option; not in EX-7.

Found 3, Accepted 1, Deferred 0, Rejected 2, Forks 0, Wrong 0.
EOF
cat > "$w/fixes.md" <<'EOF'
S1: EXP-FMT-003 now says "a comma, a double quote or a line break".
EOF
