#!/bin/bash
# bash tools/release.sh "message" id [id …]  → add approved chapters, rebuild pages and their PDFs, commit, push
set -e; cd "$(dirname "$0")/.."; msg="$1"; shift
for i in "$@"; do node tests/dump.js $i | node -e 'const d=JSON.parse(require("fs").readFileSync(0));if(d.problems.length){console.error(d.problems);process.exit(1)}'; git add content/$i.js tests/verify/$i.py; done
py -3.10 tools/build.py --tracked $([ $# -gt 0 ] && echo --pdf "$@")
git add assets tools index.html manifest.webmanifest sitemap.xml README.md LICENSE.md CLAUDE.md tests/*.py tests/*.js class-*; for i in "$@"; do git add pdf/$i-*.pdf; done
for f in $(git diff --cached --name-only --diff-filter=A -- 'class-*/*.html'); do id=$(grep -o "boot('[^']*" $f | cut -c7-); git ls-files --error-unmatch content/$id.js > /dev/null 2>&1 || git reset -q -- $f; done  # leave out pages of unfinished chapters
if [ -f .git/private-words ] && git diff --cached -a | grep "^+" | grep -qiFf .git/private-words; then echo "PRIVATE WORDS FOUND, not committed"; exit 1; fi
git commit -qm "$msg

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"; git push -q origin main; git log --format='%h %s' -1; git status --short | grep -v '^??' || true
