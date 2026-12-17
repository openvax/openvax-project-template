[![Checks](https://github.com/openvax/openvax-project-template/actions/workflows/checks.yml/badge.svg)](https://github.com/openvax/openvax-project-template/actions/workflows/checks.yml)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/downloads/)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

# openvax-project-template

Template repository and packaging baseline for new OpenVax Python 3.11+ libraries.

## Installation and First Use

Install the template package directly from a checkout (editable for local development) or verify a
fresh wheel build:

```bash
pip install -e ".[dev]"
./lint.sh
./test.sh
```

Import smoke check:

```python
import openvax_project_template

print(openvax_project_template.__version__)
```

## What This Template Provides

- **Modern PEP 621 packaging** in [pyproject.toml](pyproject.toml) targeting Python `>=3.11` with
  an open upper bound and classifiers for Python 3.11–3.14.
- **Simple default installs:** Routinely used runtime dependencies belong in
  `[project].dependencies`; `[project.optional-dependencies]` is reserved for developer/docs
  tooling or documented runtime/licensing constraints.
- **Coordinated scientific stack guidance** in
  [docs/dependency-policy.md](docs/dependency-policy.md):
  - Use **pandas 3+** where tabular data is needed and **Biotite** for covered shared sequence and
    structure operations.
  - Use **scikit-bio** selectively for distinct compositional, diversity, distance, ordination, or
    phylogenetic needs; do not add unused scientific libraries to lightweight infrastructure or
    serialization packages.
  - Verify semantic equivalence before substituting between Biotite and scikit-bio.
  - Keep reference data and model downloads separate from `pip install`, with a single owning
    package and recorded provenance (for example via [datacache](https://github.com/openvax/datacache)).
- **Automated CI verification** in
  [.github/workflows/checks.yml](.github/workflows/checks.yml): Ruff + `ty --error-on-warning`,
  fresh wheel build and isolated wheel install, `pip check`, and `pytest` across Python 3.11,
  3.12, 3.13, and 3.14.

## Project Layout

```text
pyproject.toml                  PEP 621 package metadata, dependencies, Ruff & pytest config
openvax_project_template/       Importable package with single-source `__version__`
tests/                          Pytest unit and metadata smoke tests
docs/dependency-policy.md       Coordinated OpenVax stack, install, and release-order policy
.github/workflows/checks.yml    Lint + Python 3.11–3.14 wheel-install, `pip check`, and test CI
lint.sh                         Local Ruff + `ty --error-on-warning` check
test.sh                         Local pytest runner
RELEASING.md                    Wheel build, verification, and PyPI release checklist
```

## Adapting This Template for a New Project

1. Rename `openvax_project_template/` to your package name and update `name`, `description`,
   `urls`, `[tool.setuptools.dynamic]`, and `[tool.setuptools.packages.find]` in
   [pyproject.toml](pyproject.toml).
2. Add only the runtime dependencies your package genuinely uses to `[project].dependencies`,
   following [docs/dependency-policy.md](docs/dependency-policy.md).
3. Keep `__version__` in `<your_package>/__init__.py` (or `<your_package>/version.py`) as the
   single version source referenced by `pyproject.toml`.
4. Update `lint.sh` and `tests/` for your package name and add scientific semantic regression tests
   for any domain algorithms.
5. Follow [RELEASING.md](RELEASING.md) for wheel verification and bottom-up release coordination.
