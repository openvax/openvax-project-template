#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${PYTHON:-}" ]]; then
  if [[ -n "${VIRTUAL_ENV:-}" && -x "${VIRTUAL_ENV}/bin/python" ]]; then
    PYTHON="${VIRTUAL_ENV}/bin/python"
  elif [[ -x ".venv/bin/python" ]]; then
    PYTHON=".venv/bin/python"
  else
    PYTHON="python3"
  fi
fi

PYTHON_EXE="$("${PYTHON}" -c 'import sys; print(sys.executable)')"

if "${PYTHON}" -m ruff --version >/dev/null 2>&1; then
  "${PYTHON}" -m ruff check openvax_project_template tests
else
  ruff check openvax_project_template tests
fi
echo "Passes ruff check"

if "${PYTHON}" -m ty --version >/dev/null 2>&1; then
  "${PYTHON}" -m ty check --python "${PYTHON_EXE}" --error-on-warning openvax_project_template tests
else
  env -u VIRTUAL_ENV ty check --python "${PYTHON_EXE}" --error-on-warning openvax_project_template tests
fi
echo "Passes ty check"
