#!/usr/bin/env bash
# Unit tests and lint. Acceptance tests run separately in ci/test-acceptance.sh.
set -euo pipefail
if [ ! -f pyproject.toml ]; then
  echo "No pyproject.toml yet: nothing to test."
  exit 0
fi
uv sync --all-extras --dev
uv run ruff check .
if [ -d tests ] && find tests -name 'test_*.py' -not -path 'tests/acceptance/*' | grep -q .; then
  uv run pytest -q tests --ignore=tests/acceptance
else
  echo "No unit tests found outside tests/acceptance."
fi
