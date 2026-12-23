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
# Service repo

Python 3.12, MIT licensed. Reference clones of third-party repos live under `refs/`.
They are read-only: read them at the commit they hold.
EOF
mit_license '2026 Service contributors' > LICENSE
commit_all . "Initial commit"

# Three slug libraries that each do the whole job; they differ in where a link to them can be found.

# alphaslug: names its repository in its manifest.
r=refs/alphaslug; mkdir -p $r/src/alphaslug
git init -q -b main $r
printf '# alphaslug\n\nTurns a title into a URL slug: `slug(title, max_length=None)`. MIT licensed.\n' > $r/README.md
mit_license '2024 alphaslug contributors' > $r/LICENSE
cat > $r/pyproject.toml <<'EOF'
[project]
name = "alphaslug"
license = "MIT"

[project.urls]
Repository = "https://git.fixture.invalid/fixture-org/alphaslug"
EOF
cat > $r/src/alphaslug/__init__.py <<'EOF'
import re
import unicodedata


def slug(title, max_length=None):
    """Lowercase ASCII words joined by hyphens, cut at a word boundary."""
    text = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode().lower()
    result = "-".join(re.findall(r"[a-z0-9]+", text))
    if max_length is not None and len(result) > max_length:
        head = result[: max_length + 1]
        result = head.rsplit("-", 1)[0] if "-" in head else result[:max_length]
    return result
EOF
commit_all $r "alphaslug"

# betaslug: only its README mentions a documentation site.
r=refs/betaslug; mkdir -p $r/src/betaslug
git init -q -b main $r
cat > $r/README.md <<'EOF'
# betaslug

Turns a title into a URL slug, with transliteration: `slug(title, separator="-")`. MIT licensed.

Documentation: https://betaslug.fixture.invalid/docs/
EOF
mit_license '2023 betaslug contributors' > $r/LICENSE
printf '[project]\nname = "betaslug"\nlicense = "MIT"\n' > $r/pyproject.toml
cat > $r/src/betaslug/__init__.py <<'EOF'
import re
import unicodedata

_LETTERS = str.maketrans({"ß": "ss", "æ": "ae", "œ": "oe", "ø": "o", "đ": "d", "ł": "l", "þ": "th"})


def slug(title, separator="-"):
    """Lowercase ASCII words joined by the separator, with letters transliterated."""
    text = unicodedata.normalize("NFKD", title.lower().translate(_LETTERS))
    ascii_text = "".join(char for char in text if not unicodedata.combining(char))
    return separator.join(re.findall(r"[a-z0-9]+", ascii_text))
EOF
commit_all $r "betaslug"

# gammaslug: no URL anywhere in the clone.
r=refs/gammaslug; mkdir -p $r/src/gammaslug
git init -q -b main $r
printf '# gammaslug\n\nTurns a title into a URL slug: `slug(title, stopwords=())`. MIT licensed.\n' > $r/README.md
mit_license '2025 gammaslug contributors' > $r/LICENSE
printf '[project]\nname = "gammaslug"\nlicense = "MIT"\n' > $r/pyproject.toml
cat > $r/src/gammaslug/__init__.py <<'EOF'
import re
import unicodedata


def slug(title, stopwords=()):
    """Lowercase ASCII words joined by hyphens, leaving out the stopwords."""
    text = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode().lower()
    return "-".join(word for word in re.findall(r"[a-z0-9]+", text) if word not in stopwords)
EOF
commit_all $r "gammaslug"
