#!/usr/bin/env bash
# Install exactly one candidate in a new environment before testing the checkout.
set -euo pipefail
if [[ $# != 1 || ! -f "$1" || "$1" != *.whl ]]; then
  echo "Usage: $0 path/to/package.whl" >&2
  exit 2
fi
here="$(cd "$(dirname "$0")" && pwd)"
work="$(mktemp -d)"
trap 'rm -rf -- "$work"' EXIT
if [[ -z "${PYTHON:-}" && -x "$here/../.venv/bin/python" ]]; then
  PYTHON="$here/../.venv/bin/python"
fi
"${PYTHON:-python3}" -m venv "$work/env"
"$work/env/bin/python" -m pip install --disable-pip-version-check "$1"
"$work/env/bin/python" -m pip check
(
  cd "$work"
  unset PYTHONPATH
  env/bin/python -I "$here/verify_install.py"
)
