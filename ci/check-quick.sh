#!/usr/bin/env bash
set -euo pipefail
arg="${1:-origin/main}"
case "$arg" in refs/*) base="$arg" ;; origin/*) base="refs/remotes/$arg" ;; *) base="refs/heads/$arg" ;; esac
files=$(git diff --name-only "$base"...HEAD -- . ':!ci' ':!.github' | wc -l)
lines=$(git diff --numstat "$base"...HEAD -- . ':!ci' ':!.github' | awk '{s+=$1+$2} END {print s+0}')
if [ "$files" -gt 3 ] || [ "$lines" -gt 40 ]; then
  echo "Too large for the quick track: $files files, $lines lines. Switch to the change track."
  exit 1
fi
