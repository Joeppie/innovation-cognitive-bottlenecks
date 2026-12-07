#!/usr/bin/env bash
# Rebuild index.html + the PDF, commit, and push; GitHub Pages republishes within a minute.
set -euo pipefail
cd "$(dirname "$0")/.."

PY=.venv/bin/python
[ -x "$PY" ] || PY=python3

"$PY" tooling/build_doc.py

git add -A
git commit -m "rebuild document $(date -u +%Y-%m-%dT%H:%MZ)"
git push