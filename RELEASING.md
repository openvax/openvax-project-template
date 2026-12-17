# Releasing

Use this checklist when releasing an OpenVax package built from this template.

## 1. Check Dependency Release Order

If your release requires new features or compatibility fixes from another OpenVax package, release
lower layers to PyPI first and confirm they install cleanly before bumping minimum floors in
downstream packages (see [docs/dependency-policy.md](docs/dependency-policy.md#6-dependency-ownership-and-release-order)).

## 2. Bump Version and Verify Locally

1. Bump `__version__` in `openvax_project_template/__init__.py` following
   [Semantic Versioning](https://semver.org/) in the pull request you plan to release.
2. Run lint, typing, and unit/regression tests:

   ```bash
   ./lint.sh
   ./test.sh
   ```

3. Build a fresh wheel and sdist, install the wheel into an isolated virtual environment, and run
   `pip check` plus an import smoke test:

   ```bash
   rm -rf dist/ build/
   python -m build
   python -m venv /tmp/release-smoke-venv
   /tmp/release-smoke-venv/bin/pip install dist/*.whl
   /tmp/release-smoke-venv/bin/pip check
   /tmp/release-smoke-venv/bin/python -c "import openvax_project_template; print(openvax_project_template.__version__)"
   rm -rf /tmp/release-smoke-venv
   ```

4. Ensure local editable checkouts continue to work (`pip install -e . --no-build-isolation`).

## 3. Merge and Publish

1. Merge the pull request into the default branch after GitHub Actions checks pass across Python
   3.11–3.14.
2. Tag the release commit (`vX.Y.Z`) and publish the verified artifacts from `dist/` via GitHub
   Actions PyPI Trusted Publishing or `twine upload dist/*`.

Note: Modern PEP 621 builds read `README.md` directly as Markdown (`readme = "README.md"` in
`pyproject.toml`); `pandoc` and `pypandoc` are not needed.
