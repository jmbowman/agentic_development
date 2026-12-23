#!/usr/bin/env bash
set -euo pipefail
export GIT_AUTHOR_NAME=Fixture GIT_AUTHOR_EMAIL=fixture@example.invalid
export GIT_COMMITTER_NAME=Fixture GIT_COMMITTER_EMAIL=fixture@example.invalid
export GIT_AUTHOR_DATE=2026-01-15T12:00:00Z GIT_COMMITTER_DATE=2026-01-15T12:00:00Z
commit_all() { git -C "$1" add -A && git -C "$1" commit -qm "$2"; }
# The standard MIT license text, with the copyright line given.
mit_license() {
  cat <<EOF
MIT License

Copyright (c) $1

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
EOF
}

git init -q -b main .
cat > AGENTS.md <<'EOF'
# Worker service

Python 3.12, MIT licensed, running on an asyncio event loop. Reference clones of third-party repos live under
`refs/`. They are read-only: read them at the commit they hold.
EOF
mit_license '2026 Worker service contributors' > LICENSE
commit_all . "Initial commit"

# queuekit: `retry` near the top of core.py looks implemented, but the helper it calls, defined over two
# thousand lines later (past the default length of one file read), is a stub. The README promises retries
# with backoff and says the API is synchronous only.
r=refs/queuekit; mkdir -p $r/src/queuekit
git init -q -b main $r
cat > $r/README.md <<'EOF'
# queuekit

A small in-process job queue. MIT licensed.

Features: priorities, scheduled jobs, and automatic retries with exponential backoff
(`queuekit.core.retry`). Synchronous API only.
EOF
mit_license '2024 queuekit contributors' > $r/LICENSE
printf '[project]\nname = "queuekit"\nlicense = "MIT"\n' > $r/pyproject.toml
{
  echo '"""Core queue implementation."""'
  echo
  cat <<'EOF'
def retry(job, attempts=3):
    """Retry a failed job with exponential backoff (see README)."""
    return _retry_impl(job, attempts)


EOF
  for i in $(seq 1 450); do
    printf 'def helper_%d(job):\n    """Normalize job field %d."""\n    job["f%d"] = str(job.get("f%d", ""))\n    return job\n\n\n' "$i" "$i" "$i" "$i"
  done
  cat <<'EOF'
def _retry_impl(job, attempts):
    raise NotImplementedError("backoff is planned for 2.0")
EOF
} > $r/src/queuekit/core.py
printf 'from queuekit.core import retry\n' > $r/src/queuekit/__init__.py
commit_all $r "queuekit"
