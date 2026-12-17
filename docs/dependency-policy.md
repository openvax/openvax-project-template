# OpenVax Dependency, Packaging, and Release Policy

This document encodes the coordinated OpenVax Python packaging and scientific dependency policy
(tracked in [openvax/openvax#6](https://github.com/openvax/openvax/issues/6),
[openvax/openvax-project-template#2](https://github.com/openvax/openvax-project-template/issues/2),
and [openvax/openvax-project-template#3](https://github.com/openvax/openvax-project-template/issues/3)).
Use it as the default baseline when creating or modernizing an OpenVax package.

## 1. Python and NumPy Baseline

- **Minimum Python version:** Declare `requires-python = ">=3.11"` in `pyproject.toml`.
- **Open upper bound:** Leave the upper Python bound open unless a concrete, demonstrated runtime
  incompatibility requires pinning one (document the issue link if pinned).
- **CI matrix:** Test installation and the relevant test suite on Python **3.11, 3.12, 3.13, and
  3.14**. Report genuine upstream dependency blockers rather than forcing an incompatible install.
- **NumPy baseline:** Packages using numerical arrays should target a compatible `numpy>=2.0`
  baseline tested alongside the Python 3.11–3.14 matrix.

## 2. Coordinated Scientific Stack

Choose shared libraries intentionally rather than reinventing core primitives or duplicating
overlapping dependencies across repositories:

| Need | Preferred default | Notes |
| --- | --- | --- |
| Tabular data & DataFrames | **pandas 3+** (`pandas>=3.0`) | Use whenever tabular data frames are required. Do not assume legacy pandas 1.x/2.x implicit copy behavior. |
| Sequence & structure operations | **Biotite** (`biotite>=1.0`) | Default for covered shared sequence, alignment, and structure operations across the OpenVax stack. |
| Compositional, diversity, distance, ordination, & phylogenetics | **scikit-bio** (`scikit-bio>=0.6`) | Use selectively for distinct compositional/diversity/distance/ordination/phylogenetic algorithms. |
| Serialization, schemas, CLI orchestration, or infrastructure | **Python standard library** | **Do not add unused scientific libraries by default.** Infrastructure and template packages keep `dependencies = []` (or minimal runtime deps). |

### Biotite and scikit-bio Are Not Blindly Interchangeable

Biotite and scikit-bio overlap on parts of sequence I/O and alignment, but they are **not
interchangeable across all algorithms, conventions, or edge cases** (for example, gap penalty
conventions, tie-breaking, coordinate indexing, alphabet validation, or phylogenetic/diversity
models).

Before replacing an existing dependency or implementation with Biotite or scikit-bio:

1. Write scientific semantic regression tests comparing outputs on representative inputs and edge
   cases.
2. Verify equivalent semantics, or explicitly document any intentional source/output differences
   in the PR and release notes.
3. Never treat dependency consolidation as an unverified drop-in substitution.

## 3. Simple Installs Over Fragmented Runtime Extras

- **Normal requirements by default:** Put routinely used runtime dependencies directly in
  `[project].dependencies` so a plain `pip install <package>` works out of the box without users
  needing to memorize fragmented extra names.
- **When `[project.optional-dependencies]` is appropriate:**
  - Developer, lint, test, and documentation tooling (`dev`, `docs`).
  - A **documented, concrete runtime or licensing constraint** — for example, optional cloud
    storage SDKs (`boto3`, `google-cloud-storage`), GPU-only deep learning backends, or wrappers
    around externally licensed third-party binaries.
- **Document every retained runtime extra:** Any non-tooling extra in `pyproject.toml` must state
  its concrete reason in `pyproject.toml` and `README.md`.

## 4. Keep Data and Model Downloads Separate from `pip install`

- Never bundle large reference genomes, biological databases, or ML weights inside wheels or
  trigger network downloads during `pip install`.
- Fetch reference datasets and model weights explicitly via a dedicated CLI command or
  [datacache](https://github.com/openvax/datacache).
- Assign every downloadable dataset or model bundle to **one explicit owning package** and record
  provenance (release/version identifier, source URL or registry mirror, and cryptographic
  checksum).

## 5. Verification Checklist

Every package PR and release should verify:

1. **Fresh wheel build and isolated install:** Build a wheel (`python -m build --wheel`), install
   the built `.whl` into a clean virtual environment (`pip install dist/*.whl`), and run an import
   / CLI smoke check against the installed wheel (not only the editable source tree).
2. **Dependency integrity:** Run `pip check` in the clean wheel environment and in the test
   environment with zero broken requirements.
3. **Lint and static typing:** Run `./lint.sh` (`ruff check` and `ty check --error-on-warning`).
4. **Tests and scientific regressions:** Run `./test.sh` (`pytest`) across Python 3.11–3.14,
   including scientific semantic regression tests whenever algorithms or scientific dependencies
   change.
5. **Preserve published compatibility and editable workflows:** Ensure normal PyPI installs of
   published versions continue to resolve cleanly alongside editable local development
   (`pip install -e . --no-build-isolation`).

## 6. Dependency Ownership and Release Order

Integration packages span multiple OpenVax layers. When coordinating breaking or floor-raising
changes (such as Python 3.11+, pandas 3+, or Biotite adoption), release bottom-up so every layer
installs cleanly from PyPI before dependents bump their minimum floors:

| Layer | Examples | Ownership & release rule |
| --- | --- | --- |
| 1. Foundations & caching | `datacache`, `gtfparse`, `serializable`, `typechecks` | Own download/cache plumbing and base formats; release first. |
| 2. Annotation & sequence modeling | `pyensembl`, `varcode`, `isovar`, `orfdata`, `pepdata`, `mhcnames` | Own genome/transcript/variant/peptide semantics; bump lower-layer floors only after Layer 1 is on PyPI. |
| 3. Immunogenicity & MHC prediction | `mhctools`, `mhcflurry`, `topiary` | Own predictor adapters, model download CLIs, and epitope ranking; release before downstream applications. |
| 4. End-to-end applications & pipelines | `vaxrank`, `openvax2` | Own clinical/vaccine workflows and cross-tool contracts; pin compatible lower-layer floors and run end-to-end integration tests against published wheels. |

Never commit directly to `main`/`master`; land dependency updates via pull requests after CI
passes fresh wheel-install checks, `pip check`, and regression tests.
