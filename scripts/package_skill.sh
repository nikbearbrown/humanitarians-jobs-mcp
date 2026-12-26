#!/usr/bin/env bash
# Build a downloadable zip of the Job & Co-op Advisor skill for upload as a custom skill
# (e.g. claude.ai Settings → Capabilities → Skills). The zip holds one folder,
# job-coop-advisor/, with SKILL.md and its templates/ beside it.
#
# Usage: scripts/package_skill.sh            → dist/job-coop-advisor.zip
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
NAME="job-coop-advisor"
OUT="$ROOT/dist"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT

SKILL="$ROOT/skills/$NAME/SKILL.md"
[[ -f "$SKILL" ]] || { echo "missing $SKILL" >&2; exit 1; }
head -1 "$SKILL" | grep -qx -- '---' || { echo "SKILL.md must start with YAML front matter" >&2; exit 1; }
grep -q "^name: $NAME$" "$SKILL" || { echo "front matter name must be $NAME" >&2; exit 1; }

mkdir -p "$STAGE/$NAME/templates" "$OUT"
cp "$SKILL" "$STAGE/$NAME/SKILL.md"
cp "$ROOT/templates/shortlist.md" "$ROOT/templates/interview-feedback.md" "$STAGE/$NAME/templates/"

# Every relative link in SKILL.md must resolve inside the zip.
while IFS= read -r link; do
  [[ -f "$STAGE/$NAME/$link" ]] || { echo "SKILL.md links to $link, which is not in the zip" >&2; exit 1; }
done < <(grep -oE '\]\([^)#]+\)' "$SKILL" | sed -E 's/^\]\(//; s/\)$//' | grep -vE '^[a-z]+://')

rm -f "$OUT/$NAME.zip"
(cd "$STAGE" && zip -qrX "$OUT/$NAME.zip" "$NAME")
echo "built $OUT/$NAME.zip"
unzip -l "$OUT/$NAME.zip"
