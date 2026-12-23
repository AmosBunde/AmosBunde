#!/usr/bin/env bash
# Each commit may only touch the paths its node prefix allows.
# Any git failure stops the script with a non-zero status.
set -euo pipefail
arg="${1:-origin/main}"
# Resolve the base to a fully qualified ref, so a tag or a look-alike branch cannot stand in for it.
case "$arg" in
  refs/*)    base="$arg" ;;
  origin/*)  base="refs/remotes/$arg" ;;
  *)         base="refs/heads/$arg" ;;
esac
git rev-parse --verify --quiet "$base^{commit}" >/dev/null || { echo "BLOCKED: base '$arg' ($base) not found"; exit 1; }
git merge-base "$base" HEAD >/dev/null || { echo "BLOCKED: no common history with $base"; exit 1; }
commits=$(git rev-list "$base"..HEAD)
# Protected paths match the folder itself as well as anything under it.
protected='^((docs/spec|tests/acceptance|ci|\.github)(/|$)|(docs|tests)$)'
list=$(mktemp)
raw=$(mktemp)
trap 'rm -f "$list" "$raw"' EXIT
status=0
for c in $commits; do
  subj=$(git log -1 --format=%s "$c")
  parents=$(git log -1 --format=%P "$c")
  allowed=''
  deny=''
  if [[ "$parents" == *" "*" "* ]]; then
    # Git cannot recompute a merge of three or more parents.
    echo "BLOCKED $c: merges may have only two parents: $subj"; status=1; continue
  elif [[ "$parents" == *" "* ]]; then
    # Merge: only what differs from the automatic merge, held to the [impl] rule.
    git show --remerge-diff --no-renames --name-only --format= -z "$c" >"$list"
    git show --remerge-diff --no-renames --raw --format= -z "$c" >"$raw"
  else
    case "$subj" in
      "[init]"*) allowed='^(ci|\.github)(/|$)' ;;
      "[spec]"*) allowed='^docs/spec/' ;;
      "[test]"*) allowed='^tests/acceptance/' ;;
      "[docs]"*) allowed='^(docs/|README\.md$)'; deny='^docs/spec(/|$)' ;;
      "[impl]"*) ;;
      *) echo "BLOCKED $c: no node prefix: $subj"; status=1; continue ;;
    esac
    git diff-tree --root --no-commit-id --name-only -r -z "$c" >"$list"
    git diff-tree --root --no-commit-id --raw -r -z "$c" >"$raw"
  fi
  bad=''
  f=''
  # -z keeps unusual file names unquoted, so they cannot dodge the patterns.
  while IFS= read -r -d '' f; do
    if [ -n "$deny" ] && [[ "$f" =~ $deny ]]; then
      bad+="  $(printf '%q' "$f")"$'\n'
    elif [ -n "$allowed" ]; then
      [[ "$f" =~ $allowed ]] || bad+="  $(printf '%q' "$f")"$'\n'
    elif [[ "$f" =~ $protected ]]; then
      bad+="  $(printf '%q' "$f")"$'\n'
    fi
  done <"$list"
  if [ -n "$f" ]; then echo "BLOCKED $c: unexpected git output: $f"; status=1; fi
  # Symbolic links and submodule entries could point a protected path somewhere else.
  links=$(tr '\0' '\n' <"$raw" | awk '/^:/ { if ($2 == "120000" || $2 == "160000") print "  new mode " $2 }')
  if [ -n "$links" ]; then
    echo "BLOCKED $c ($subj) adds a symbolic link or submodule entry:"; printf '%s\n' "$links"; status=1
  fi
  if [ -n "$bad" ]; then
    echo "BLOCKED $c ($subj) touches paths outside its node:"; printf '%s' "$bad"; status=1
  fi
done
# Whatever route they took, no symbolic link or submodule entry may sit in the final tree.
final=$(git ls-tree -r -z HEAD | tr '\0' '\n' | awk '$1 == "120000" || $1 == "160000" { sub(/^[^\t]*\t/, ""); print "  " $0 }')
if [ -n "$final" ]; then
  echo "BLOCKED: the tree at HEAD holds symbolic links or submodule entries:"; printf '%s\n' "$final"; status=1
fi
exit $status
