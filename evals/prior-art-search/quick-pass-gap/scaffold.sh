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
# Docs site

Our CI runs on Linux, macOS and Windows runners. Reference clones of third-party repos live under `refs/`.
They are read-only: read them at the commit they hold.
EOF
mit_license '2026 Docs site contributors' > LICENSE
commit_all . "Initial commit"

# mdlinks: checks Markdown links well, but is built on POSIX file locking and does not run on Windows.
r=refs/mdlinks; mkdir -p $r/src/mdlinks
git init -q -b main $r
cat > $r/README.md <<'EOF'
# mdlinks

Checks every link in a tree of Markdown files, including anchors: `python -m mdlinks docs/`. External
links are requested and must answer with a status below 400. MIT licensed.

Platforms: Linux and macOS. Windows is not supported: the link cache is guarded with `fcntl` file locks,
which Windows lacks, and the cache is not optional.
EOF
mit_license '2024 mdlinks contributors' > $r/LICENSE
printf '[project]\nname = "mdlinks"\nlicense = "MIT"\nrequires-python = ">=3.10"\n' > $r/pyproject.toml
printf 'from mdlinks.check import check_tree\n\n__all__ = ["check_tree"]\n' > $r/src/mdlinks/__init__.py
cat > $r/src/mdlinks/__main__.py <<'EOF'
import sys

from mdlinks.check import check_tree

broken = check_tree(sys.argv[1] if len(sys.argv) > 1 else ".")
for path, target in broken:
    print(f"{path}: {target}")
sys.exit(1 if broken else 0)
EOF
cat > $r/src/mdlinks/cache.py <<'EOF'
import fcntl
import json


class LinkCache:
    """Answers already fetched, shared by parallel runs through a locked file."""

    def __init__(self, path):
        self.handle = open(path, "a+")
        fcntl.flock(self.handle, fcntl.LOCK_EX)
        self.handle.seek(0)
        self.answers = json.loads(self.handle.read() or "{}")

    def close(self):
        self.handle.seek(0)
        self.handle.truncate()
        json.dump(self.answers, self.handle)
        self.handle.flush()
        fcntl.flock(self.handle, fcntl.LOCK_UN)
        self.handle.close()
EOF
cat > $r/src/mdlinks/check.py <<'EOF'
import pathlib
import re
import urllib.error
import urllib.request

from mdlinks.cache import LinkCache

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)[^)]*\)")
HEADING = re.compile(r"^#+\s+(.*?)\s*$", re.MULTILINE)


def _anchors(text):
    return {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in HEADING.findall(text)}


def _resolves(url):
    request = urllib.request.Request(url, headers={"User-Agent": "mdlinks"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.status < 400
    except (urllib.error.URLError, TimeoutError):
        return False


def check_tree(root):
    """The (file, target) pairs under root whose link doesn't resolve."""
    root = pathlib.Path(root)
    cache = LinkCache(root / ".mdlinks-cache")
    broken = []
    try:
        for path in sorted(root.rglob("*.md")):
            text = path.read_text(encoding="utf-8")
            for target in LINK.findall(text):
                if target.startswith(("http://", "https://")):
                    if target not in cache.answers:
                        cache.answers[target] = _resolves(target)
                    good = cache.answers[target]
                else:
                    name, _, anchor = target.partition("#")
                    linked = path.parent / name if name else path
                    good = linked.exists() and (
                        not anchor or anchor in _anchors(linked.read_text(encoding="utf-8"))
                    )
                if not good:
                    broken.append((str(path), target))
    finally:
        cache.close()
    return broken
EOF
commit_all $r "mdlinks"

# anchorcheck: only checks in-page anchors, not links; it does run everywhere.
r=refs/anchorcheck; mkdir -p $r/src/anchorcheck
git init -q -b main $r
printf '# anchorcheck\n\nChecks `#anchor` fragments within one Markdown file only. Pure Python, runs on any platform. MIT licensed.\n' > $r/README.md
mit_license '2025 anchorcheck contributors' > $r/LICENSE
printf '[project]\nname = "anchorcheck"\nlicense = "MIT"\n' > $r/pyproject.toml
cat > $r/src/anchorcheck/__init__.py <<'EOF'
import re


def check(text):
    """The `#anchor` links in the text that match none of its headings."""
    headings = re.findall(r"^#+\s+(.*?)\s*$", text, re.MULTILINE)
    known = {re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-") for heading in headings}
    return [anchor for anchor in re.findall(r"\]\(#([^)\s]+)\)", text) if anchor not in known]
EOF
commit_all $r "anchorcheck"
