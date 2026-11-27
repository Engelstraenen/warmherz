#!/bin/zsh
# V3: gh-pages als EIN Commit aus main:neu bauen (V2.77/V2.78), nie subtree split. Remote „site3“ = Engelstraenen/warmherz-site.
set -e
cd "$(dirname "$0")/.."
python3 tools/build3.py
touch neu/.nojekyll
git add -A neu src3 tools && git commit -qm "${1:-V3 Seite aktualisiert}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || true
T=$(git rev-parse "HEAD:neu")
C=$(git commit-tree "$T" -m pages)
[ ${#C} -eq 40 ] || { echo "Commit-Hash ungültig: $C"; exit 1; }
git -c http.postBuffer=524288000 push -q -f site3 "${C}:refs/heads/gh-pages" "${C}:refs/heads/main"
echo "gh-pages = $C"
