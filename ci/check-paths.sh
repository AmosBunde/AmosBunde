#!/usr/bin/env bash
set -euo pipefail
base="${1:-origin/main}"
status=0
for c in $(git rev-list --no-merges "$base"..HEAD); do
  subj=$(git log -1 --format=%s "$c")
  files=$(git diff-tree --no-commit-id --name-only -r "$c")
  case "$subj" in
    "[init]"*) allowed='^(ci/|\.github/)' ;;
    "[spec]"*) allowed='^docs/spec/' ;;
    "[test]"*) allowed='^tests/acceptance/' ;;
    "[docs]"*) allowed='^(docs/|README\.md$)' ;;
    "[impl]"*) allowed='' ;;
    *) echo "BLOCKED $c: no node prefix: $subj"; status=1; continue ;;
  esac
  if [ -n "$allowed" ]; then
    bad=$(echo "$files" | grep -vE "$allowed" || true)
  else
    bad=$(echo "$files" | grep -E '^(docs/spec/|tests/acceptance/)' || true)
  fi
  if [ -n "$bad" ]; then
    echo "BLOCKED $c ($subj) touches paths outside its node:"; echo "$bad"; status=1
  fi
done
exit $status
