#!/usr/bin/env bash
# Format, lint, test, then the deep ambiguity checks side by side.
set -euo pipefail
cd "$(dirname "$0")/.."

uv run ruff format --check .
uv run ruff check .
uv run pytest -q --tb=short --maxfail=5
uv run python tests/deep_check.py short &
short=$!
uv run python tests/deep_check.py merged &
merged=$!
wait "$short"
wait "$merged"
