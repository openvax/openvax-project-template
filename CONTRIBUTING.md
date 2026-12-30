# Contributing

## Project conventions

- **Branches** — Start a topic branch from `master`. Merge a pull request after Checks passes.
- **Version** — Set `__version__` in the package initializer. Bump it in the release pull request.
- **Checks** — Run the commands below. CI checks the installed wheel on Python 3.11–3.14 before testing the editable source.
- **Release status** — This starter is for copying. Publishing is disabled. When adapting it,
  document the distribution name, release owner and publication method here and follow
  [RELEASING.md](RELEASING.md).

## Local checks

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pip check
./lint.sh
./test.sh
```

`./lint.sh` runs Ruff and ty with warnings treated as errors. Choose additional Ruff rules in
`pyproject.toml` as the project grows. Pass pytest options through the test script, for example
`./test.sh -k count`. Both scripts accept an explicit interpreter in `PYTHON`.

## Changes to the API and CLI

Keep each public function in a focused module, document parameters, return values and errors
in NumPy style, and export the supported interface from the package initializer. Use
`logging.getLogger(__name__)` for library diagnostics when needed. Keep parsing, printing and
exit codes in the CLI. Share defaults with the API.

Use top-level pytest functions, plain assertions and small local fixtures. Test the behavior
through the public API and through the CLI, including one failure. Parse machine output as a
whole and keep diagnostics on stderr. Update the [usage guide](docs/usage.md) alongside changes.
