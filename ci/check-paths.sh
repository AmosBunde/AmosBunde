#!/usr/bin/env bash
# Each commit may only touch the paths its node prefix allows.
# Any git failure stops the script with a non-zero status.
set -euo pipefail
base="${1:-origin/main}"
git rev-parse --verify --quiet "$base^{commit}" >/dev/null || { echo "BLOCKED: base '$base' not found"; exit 1; }
git merge-base "$base" HEAD >/dev/null || { echo "BLOCKED: no common history with $base"; exit 1; }
commits=$(git rev-list "$base"..HEAD)
protected='^(docs/spec/|tests/acceptance/|ci/|\.github/)'
list=$(mktemp)
trap 'rm -f "$list"' EXIT
status=0
for c in $commits; do
  subj=$(git log -1 --format=%s "$c")
  parents=$(git log -1 --format=%P "$c")
  allowed=''
  if [[ "$parents" == *" "*" "* ]]; then
    # Git cannot recompute a merge of three or more parents.
    echo "BLOCKED $c: merges may have only two parents: $subj"; status=1; continue
  elif [[ "$parents" == *" "* ]]; then
    # Merge: only what differs from the automatic merge, held to the [impl] rule.
    git show --remerge-diff --no-renames --name-only --format= -z "$c" >"$list"
  else
    case "$subj" in
      "[init]"*) allowed='^(ci/|\.github/)' ;;
      "[spec]"*) allowed='^docs/spec/' ;;
      "[test]"*) allowed='^tests/acceptance/' ;;
      "[docs]"*) allowed='^(docs/|README\.md$)' ;;
      "[impl]"*) ;;
      *) echo "BLOCKED $c: no node prefix: $subj"; status=1; continue ;;
    esac
    git diff-tree --root --no-commit-id --name-only -r -z "$c" >"$list"
  fi
  bad=''
  f=''
  # -z keeps unusual file names unquoted, so they cannot dodge the patterns.
  while IFS= read -r -d '' f; do
    if [ -n "$allowed" ]; then
      [[ "$f" =~ $allowed ]] || bad+="  $(printf '%q' "$f")"$'\n'
    elif [[ "$f" =~ $protected ]]; then
      bad+="  $(printf '%q' "$f")"$'\n'
    fi
  done <"$list"
  if [ -n "$f" ]; then echo "BLOCKED $c: unexpected git output: $f"; status=1; fi
  if [ -n "$bad" ]; then
    echo "BLOCKED $c ($subj) touches paths outside its node:"; printf '%s' "$bad"; status=1
  fi
done
exit $status
