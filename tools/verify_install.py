"""Check a non-editable installation from outside the checkout."""

import subprocess
import sysconfig
import tomllib
from importlib import import_module
from importlib.metadata import distribution
from pathlib import Path


def main() -> None:
    """Verify the import and console commands belong to this distribution."""
    root = Path(__file__).resolve().parents[1]
    config = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    project = config["project"]
    dist = distribution(project["name"])
    attr = config["tool"]["setuptools"]["dynamic"]["version"]["attr"]
    package = import_module(attr.split(".")[0])
    if not package.__file__:
        raise RuntimeError(f"Missing package initializer for {package.__name__}")
    source = Path(package.__file__).resolve()
    owned = {Path(str(f.locate())).resolve() for f in dist.files or ()}
    if source not in owned or package.__version__ != dist.version:
        raise RuntimeError(f"{source} does not match {dist.name} {dist.version}")
    print(f"Verified {dist.name} {dist.version} at {source}")
    for name in project.get("scripts", {}):
        command = Path(sysconfig.get_path("scripts")) / name
        if command.resolve() not in owned:
            raise RuntimeError(f"No installed entry point for {name}")
        version = subprocess.check_output([command, "--version"], text=True).strip()
        if version != f"{name} {dist.version}":
            raise RuntimeError(f"Unexpected CLI version: {version}")
        subprocess.run([command, "--help"], check=True)


if __name__ == "__main__":
    main()
