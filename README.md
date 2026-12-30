[![Checks](https://github.com/openvax/openvax-project-template/actions/workflows/checks.yml/badge.svg)](https://github.com/openvax/openvax-project-template/actions/workflows/checks.yml)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/downloads/)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

# openvax-project-template

Start an OpenVax Python 3.11+ package with a small library and an optional command line.
Both examples below count nonblank lines in a UTF-8 file. The default install has no dependencies.

## Try the example

From the checkout, create an environment and a four-line example. The blank line is intentional.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
printf 'oak\n\nwillow\noak\n' > trees.txt
openvax-project-template count trees.txt
# 3
openvax-project-template count trees.txt --min-length 4 --json
# {"count": 1}
```

The same function takes any iterable of text lines.

```python
from openvax_project_template import count_lines

with open("trees.txt", encoding="utf-8") as lines:
    print(count_lines(lines, min_length=4))  # 1
```

Run `openvax-project-template` for the command index and `openvax-project-template count --help`
for options. See [usage and error handling](docs/usage.md) and [how to contribute](CONTRIBUTING.md).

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

## Project layout

| Path | Responsibility |
| --- | --- |
| [openvax_project_template/lines.py](openvax_project_template/lines.py) | Public computation and defaults |
| [openvax_project_template/__init__.py](openvax_project_template/__init__.py) | Public exports and package version |
| [openvax_project_template/cli.py](openvax_project_template/cli.py) | Argument parsing, file access and presentation |
| [tests/](tests/) | API, CLI, local fixtures and packaging regression tests |
| [tools/check_wheel.sh](tools/check_wheel.sh) | Verify an installed artifact outside the source tree |

## Adapt the template

1. Rename the package directory. Replace `openvax_project_template` (import) and
   `openvax-project-template` (distribution and command) throughout the checkout, including
   `pyproject.toml`, `lint.sh`, tests, badges, links and examples. Update the description,
   authors, classifiers and project URLs. Keep the version in the package initializer.
2. Remove `tests/test_template_package.py` after trying the starter. It tests the original
   example by building a renamed copy with and without the command and a deliberately
   incomplete wheel. Retain the wheel check in CI for your own package.
3. For a library alone, remove `[project.scripts]`, `cli.py`, `tests/test_cli.py`, the
   Console classifier, the argcomplete dev dependency and the CLI documentation.
4. Replace the line counter and its tests with your API and a small fixture. Follow the
   [dependency policy](docs/dependency-policy.md) when adding requirements.
5. Update the [project conventions](CONTRIBUTING.md) and run the checks there. Verify your
   wheel using the [release checklist](RELEASING.md) before sharing it.
