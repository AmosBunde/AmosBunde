#!/usr/bin/env bash
# Acceptance tests written from the approved specification (tests/acceptance/).
set -euo pipefail
if [ ! -d tests/acceptance ]; then
  echo "No acceptance tests yet."
  exit 0
fi
if [ ! -f pyproject.toml ]; then
  uv run --with pytest pytest -q tests/acceptance
else
  uv sync --all-extras --dev
  uv run pytest -q tests/acceptance
fi
