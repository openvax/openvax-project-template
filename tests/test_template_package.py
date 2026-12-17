# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Smoke tests for package metadata, Python 3.11+ baseline, and dependency policy."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

import openvax_project_template

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_package_exposes_semver_version() -> None:
    version = openvax_project_template.__version__
    assert re.fullmatch(r"\d+\.\d+\.\d+", version), f"Unexpected version format: {version!r}"


def test_pyproject_enforces_python_311_plus_and_simple_installs() -> None:
    pyproject = tomllib.loads((REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    project = pyproject["project"]

    assert project["name"] == "openvax-project-template"
    assert project["requires-python"] == ">=3.11"

    classifiers = set(project["classifiers"])
    for minor in ("3.11", "3.12", "3.13", "3.14"):
        assert f"Programming Language :: Python :: {minor}" in classifiers
    for legacy in ("2.7", "3.6", "3.7", "3.8", "3.9", "3.10"):
        assert f"Programming Language :: Python :: {legacy}" not in classifiers

    deps = project["dependencies"]
    assert isinstance(deps, list)
    assert all(not dep.lower().startswith("six") for dep in deps)

    # Template itself is lightweight infrastructure: no fragmented runtime extras.
    extras = project.get("optional-dependencies", {})
    assert set(extras.keys()) == {"dev"}


def test_legacy_packaging_and_ci_files_removed() -> None:
    for obsolete in (".travis.yml", "setup.py", "setup.cfg", "requirements.txt", "pylintrc"):
        assert not (REPO_ROOT / obsolete).exists(), f"Obsolete file should be removed: {obsolete}"


def test_dependency_policy_documents_coordinated_stack_rules() -> None:
    policy = (REPO_ROOT / "docs" / "dependency-policy.md").read_text(encoding="utf-8")
    for expected in (
        "pandas>=3.0",
        "Biotite",
        "scikit-bio",
        "not\ninterchangeable",
        "pip check",
        "datacache",
        "requires-python = \">=3.11\"",
        "3.11, 3.12, 3.13",
    ):
        assert expected in policy, f"Expected policy clause missing: {expected!r}"
