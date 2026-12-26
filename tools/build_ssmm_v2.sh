#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
mkdir -p papers/build
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=papers/build papers/state-space-mathematical-methodology-v2.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=papers/build papers/state-space-mathematical-methodology-v2.tex
if command -v pdfinfo >/dev/null 2>&1; then
  pages="$(pdfinfo papers/build/state-space-mathematical-methodology-v2.pdf | awk '/^Pages:/ {print $2}')"
  test "$pages" = 3
fi
printf '%s\n' 'Rebuilt V2 in papers/build/; published V1 and V2 artifacts are unchanged.'
