#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ -z "${PYTHON:-}" && -x .venv/bin/python ]]; then
  PYTHON=.venv/bin/python
fi
PYTHON="$(command -v "${PYTHON:-python3}")"
"$PYTHON" -m ruff check openvax_project_template tests tools
"$PYTHON" -m ty check --python "$PYTHON" --error-on-warning openvax_project_template tests tools
