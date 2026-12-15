#!/usr/bin/env bash
set -euo pipefail
status=0
for f in 01-prd 02-app-flow 03-trd 04-backend-schema 05-design-brief 06-implementation-plan; do
  p="docs/spec/$f.md"
  if [ ! -s "$p" ]; then echo "MISSING or empty: $p"; status=1; continue; fi
  if grep -qiE 'TBD|TODO|\[placeholder\]' "$p"; then echo "Unfinished: $p"; status=1; fi
done
if ! grep -q '^## Acceptance criteria' docs/spec/01-prd.md 2>/dev/null; then
  echo "PRD has no acceptance criteria section"; status=1
fi
exit $status
