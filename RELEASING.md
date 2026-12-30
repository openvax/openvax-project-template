# Releasing

Use this checklist for a package built from the starter. Check the [release status](CONTRIBUTING.md#project-conventions) first.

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

3. With the development environment active, build the source distribution and a wheel
   from it in a new directory. Run the same check as CI.

   ```bash
   out=$(mktemp -d)
   python -m build --outdir "$out"
   ./tools/check_wheel.sh "$out"/*.whl
   ```

   The script accepts one wheel. It installs the wheel and its dependencies into a temporary
   environment, runs `pip check`, changes directories and uses isolated Python. It verifies
   the imported file against the distribution's file list, compares versions and exercises
   each installed console command with `--version` and `--help`. CI does this before installing
   the editable package. Keep the artifacts in `$out` for the release.

4. Ensure local editable checkouts continue to work (`pip install -e . --no-build-isolation`).

## 3. Merge and Publish

1. Merge the pull request into the default branch after GitHub Actions checks pass across Python
   3.11–3.14.
2. Tag the release commit (`vX.Y.Z`) and publish the verified artifacts from `$out` via GitHub
   Actions PyPI Trusted Publishing or `twine upload "$out"/*`.

Note: Modern PEP 621 builds read `README.md` directly as Markdown (`readme = "README.md"` in
`pyproject.toml`); `pandoc` and `pypandoc` are not needed.
