"""Packaging checks specific to the starter. Remove after adapting the template."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def copy_starter(target: Path) -> None:
    """Rename the distribution, command, imports, scripts and source directory."""

    def renamed(text: str) -> str:
        return text.replace("openvax_project_template", "field_notes").replace(
            "openvax-project-template", "field-notes"
        )

    files = ["LICENSE", "README.md", "pyproject.toml", "lint.sh", "test.sh"]
    for directory in ("openvax_project_template", "tools", "tests"):
        files.extend(
            str(path.relative_to(ROOT))
            for path in (ROOT / directory).rglob("*")
            if path.suffix in {".py", ".txt", ".sh"} and path.name != Path(__file__).name
        )
    for name in files:
        source = ROOT / name
        copy = target / renamed(name)
        copy.parent.mkdir(parents=True, exist_ok=True)
        copy.write_text(renamed(source.read_text(encoding="utf-8")), encoding="utf-8")
        copy.chmod(source.stat().st_mode)


def check_variant(project: Path, *, broken: bool = False) -> None:
    """Build offline using the dev tools, then exercise the isolated wheel check."""
    env = dict(os.environ, PYTHON=sys.executable, PIP_NO_INDEX="1")
    subprocess.run(
        [sys.executable, "-m", "build", "--wheel", "--no-isolation"],
        cwd=project,
        env=env,
        check=True,
    )
    (wheel,) = (project / "dist").glob("*.whl")
    result = subprocess.run(
        ["./tools/check_wheel.sh", wheel],
        cwd=project,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )
    if broken:
        assert result.returncode != 0
        assert "No module named 'field_notes'" in result.stderr, result.stderr
    else:
        assert result.returncode == 0, result.stdout + result.stderr


def test_renamed_package_with_and_without_cli(tmp_path: Path):
    for variant in ("console", "library"):
        project = tmp_path / variant
        copy_starter(project)
        if variant == "library":
            (project / "field_notes/cli.py").unlink()
            (project / "tests/test_cli.py").unlink()
            metadata = project / "pyproject.toml"
            before, after = metadata.read_text().split("[project.scripts]")
            metadata.write_text(before + after[after.index("[project.urls]") :])
        env = dict(os.environ, PYTHON=sys.executable)
        for script in ("./lint.sh", "./test.sh"):
            subprocess.run([script], cwd=project, env=env, check=True)
        check_variant(project)


def test_wheel_missing_the_package_fails_even_with_a_source_checkout(tmp_path: Path):
    copy_starter(tmp_path)
    metadata = tmp_path / "pyproject.toml"
    metadata.write_text(metadata.read_text().replace('["field_notes*"]', '["missing_package*"]'))
    check_variant(tmp_path, broken=True)
