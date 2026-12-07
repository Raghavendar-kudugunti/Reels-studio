#!/usr/bin/env bash
# Publish the cleaned public copy of this repo to GitHub, in one command.
#   ./publish.sh            build the cleaned snapshot of `main`, scan it, push it as origin/main
#   ./publish.sh --dry-run  build and scan only; print what would be published, push nothing
#
# Local `main` keeps everything (full history, third-party images, renders). The public copy is a branch `public`:
# one new commit per publish on top of the previous public commit, built from main's current files minus
#   - videos and audio (they live in Google Drive, see VIDEOS.md)
#   - third-party images: every visuals/ folder, contact and QA sheets, HeyGen check sheets, site screenshots
# with your Windows user folder replaced by C:/path/to/reels-studio, a NOTE.md in each emptied visuals folder,
# and your GitHub no-reply address as author. It refuses to push if the scan finds a key or personal data.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"; cd "$ROOT"
PUBLIC_NAME="Raghavendar Kudugunti"
PUBLIC_EMAIL="Raghavendar-kudugunti@users.noreply.github.com"
DRY=0; [ "${1:-}" = "--dry-run" ] && DRY=1

# what never goes public (extended regex on repo paths)
EXCL='\.(mp4|mov|webm|wav|mp3|m4a)$|(^|/)visuals/.*\.(png|jpe?g|webp|gif)$|_sheet\.jpg$|/qa[0-9]*/|/qa_v[0-9]+/[^/]*sheet|reels/mcp-connectors/heygen/[^/]*\.jpg$|heygen/assets/.*\.png$|(^|/)\.env'
KEEP_WAV='^pipeline/kit/'   # earshot's generated sound kit is ours and free to share

[ -z "$(git status --porcelain)" ] || echo "note: uncommitted changes are NOT published; only committed main is."
SRC=$(git rev-parse main)
TMP="$(mktemp -d)"; export GIT_INDEX_FILE="$TMP/index"
trap 'rm -rf "${TMP:?}"' EXIT
git read-tree "$SRC"

# 1. drop what never goes public
git ls-files | grep -E "$EXCL" | grep -vE "$KEEP_WAV" > "$TMP/drop" || true
[ -s "$TMP/drop" ] && tr '\n' '\0' < "$TMP/drop" | xargs -0 git rm -q --cached

# 2. replace the local user folder in text files (both slash styles)
USERNAME_LOCAL="$(basename "$HOME")"
cat > "$TMP/scrub.py" <<'PY'
import sys
bs, user = chr(92), sys.argv[1]
d = sys.stdin.buffer.read().decode("utf-8")
for sep in ("/", bs):
    d = d.replace("C:" + sep + "Users" + sep + user + sep + "reels-studio", "C:" + sep + "path" + sep + "to" + sep + "reels-studio")
    d = d.replace("C:" + sep + "Users" + sep + user, "C:" + sep + "Users" + sep + "you")
sys.stdout.buffer.write(d.encode("utf-8"))
PY
git grep -lI --cached -e "Users/$USERNAME_LOCAL" -e "Users\\\\$USERNAME_LOCAL" -e "/c/Users/$USERNAME_LOCAL" 2>/dev/null | while read -r f; do
  git show ":$f" | python "$TMP/scrub.py" "$USERNAME_LOCAL" > "$TMP/clean"
  [ -s "$TMP/clean" ] || { echo "publish: scrubbing $f produced an empty file, stopping"; exit 1; }
  git update-index --cacheinfo "100644,$(git hash-object -w "$TMP/clean"),$f"
done

# 3. a note in every visuals folder whose images were dropped
NOTE="# Images not included

This folder held screenshots and photos from third parties (news and company pages, X posts, stock photos) used as
on-screen evidence. They are left out of the public repository because they are not ours to redistribute.

To rebuild the reel, capture them again: \`pipeline/capture.mjs\` (or the reel's own capture script) re-screenshots the
public pages named in the reel's plan, storyboard or FACTS.md; X posts and supplied photos have to be added by hand.
"
grep -oE '^(.*/)?visuals/' "$TMP/drop" 2>/dev/null | sort -u | while read -r d; do
  git ls-files --error-unmatch "${d}NOTE.md" >/dev/null 2>&1 || git update-index --add --cacheinfo "100644,$(printf '%s' "$NOTE" | git hash-object -w --stdin),${d}NOTE.md"
done

# 4. scan exactly what would be published; stop on anything that looks like a key or personal data
TREE=$(git write-tree)
ME_EMAIL="$(git config user.email || true)"
KEYS=$(git grep -oIE "sk_[A-Za-z0-9]{20,}|sk-ant-[A-Za-z0-9]{10,}|xi-api-key: *[A-Za-z0-9]{12,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}" "$TREE" | grep -vE "AKIAA{16}$" || true)
PERS=$(git grep -lIiE "Users[/\\\\]$USERNAME_LOCAL([/\\\\]|$)${ME_EMAIL:+|$ME_EMAIL}" "$TREE" || true)
ENVF=$(git ls-tree -r --name-only "$TREE" | grep -E '(^|/)\.env' || true)
if [ -n "$KEYS$PERS$ENVF" ]; then
  echo "publish: stopped, the public copy would contain:"; [ -n "$KEYS" ] && echo "  possible keys: $KEYS" | cut -c1-160
  [ -n "$PERS" ] && echo "  personal data in: $PERS"; [ -n "$ENVF" ] && echo "  env files: $ENVF"; exit 1
fi

FILES=$(git ls-tree -r --name-only "$TREE" | wc -l); MB=$(git ls-tree -r -l "$TREE" | awk '{s+=$4} END {printf "%.1f", s/1048576}')
PARENT=$(git rev-parse -q --verify refs/heads/public || true)
if [ -n "$PARENT" ] && [ "$(git rev-parse "$PARENT^{tree}")" = "$TREE" ]; then echo "publish: nothing new since the last publish ($FILES files, $MB MB)."; exit 0; fi
echo "public copy: $FILES files, $MB MB; left out $(wc -l < "$TMP/drop") files; scan clean"
if [ "$DRY" = 1 ]; then
  echo "dry run: nothing committed or pushed. Changes vs the last publish:"
  [ -n "$PARENT" ] && git diff --stat "$PARENT" "$TREE" | tail -15 || echo "  (first publish)"
  exit 0
fi

# 5. commit on top of the previous public commit, then push it as origin/main
MSG="Publish $(git log -1 --format=%h "$SRC"): $(git log -1 --format=%s "$SRC")"
C=$(GIT_AUTHOR_NAME="$PUBLIC_NAME" GIT_AUTHOR_EMAIL="$PUBLIC_EMAIL" GIT_COMMITTER_NAME="$PUBLIC_NAME" GIT_COMMITTER_EMAIL="$PUBLIC_EMAIL" \
    git commit-tree "$TREE" ${PARENT:+-p "$PARENT"} -m "$MSG")
unset GIT_INDEX_FILE
git branch -f public "$C"
REELS_PUBLISH=1 git push origin public:main
echo "published $(git rev-parse --short "$C") to $(git remote get-url origin)"
