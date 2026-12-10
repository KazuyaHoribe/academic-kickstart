#!/usr/bin/env bash
# Build the site with Hugo 0.66.0 extended against the pinned theme, outside the repo.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
SCRATCH="${SCRATCH:-/private/tmp/claude-501/s/852903275253/scratchpad}"
THEME_COMMIT=adb09f8dabc937afc240ae6c25b5288d95b6071c
mkdir -p "$SCRATCH/hugo"
if [ ! -x "$SCRATCH/hugo/hugo" ]; then
  curl -sL -o "$SCRATCH/hugo/h.tgz" https://github.com/gohugoio/hugo/releases/download/v0.66.0/hugo_extended_0.66.0_macOS-64bit.tar.gz
  tar xzf "$SCRATCH/hugo/h.tgz" -C "$SCRATCH/hugo" hugo
fi
rsync -a --delete --exclude .git --exclude .git-backup --exclude '.git.broken-*' --exclude .superpowers --exclude themes "$REPO/" "$SCRATCH/site/"
if [ "$(git -C "$SCRATCH/site/themes/academic" rev-parse HEAD 2>/dev/null)" != "$THEME_COMMIT" ]; then
  rm -rf "$SCRATCH/site/themes/academic"
  git clone -q https://github.com/gcushen/hugo-academic.git "$SCRATCH/site/themes/academic"
  git -C "$SCRATCH/site/themes/academic" checkout -q "$THEME_COMMIT"
fi
rm -rf "$SCRATCH/public"
out="$(cd "$SCRATCH/site" && "$SCRATCH/hugo/hugo" -d "$SCRATCH/public" 2>&1)"
echo "$out" | tail -3
if echo "$out" | grep -q "ERROR"; then echo "$out" | grep ERROR; exit 1; fi
