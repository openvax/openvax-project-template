# PYTHON_ARGCOMPLETE_OK
"""Optional console entry point for the line counter."""

import argparse
import importlib
import json
import os
import sys
from pathlib import Path

from . import __version__, count_lines
from .lines import DEFAULT_MIN_LENGTH


def build_parser() -> argparse.ArgumentParser:
    """Build the command index without reading inputs."""
    parser = argparse.ArgumentParser(
        prog="openvax-project-template", description="Inspect a UTF-8 text file."
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command", metavar="COMMAND")
    count = commands.add_parser("count", help="Count nonblank lines in a file.")
    if sys.version_info >= (3, 14) and (
        "NO_COLOR" in os.environ or os.environ.get("TERM") == "dumb"
    ):
        parser.color = count.color = False
    count.add_argument("file", type=Path, help="UTF-8 text file to read.")
    count.add_argument(
        "--min-length",
        type=int,
        default=DEFAULT_MIN_LENGTH,
        help="Minimum characters after trimming whitespace (default %(default)s).",
    )
    count.add_argument("--json", action="store_true", help="Print the count as JSON.")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Parse command arguments and write the result to stdout."""
    parser = build_parser()
    if "_ARGCOMPLETE" in os.environ:
        try:
            completion = importlib.import_module("argcomplete")
        except ModuleNotFoundError as exc:
            if exc.name != "argcomplete":
                raise
        else:
            completion.autocomplete(parser)
        return 0

    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0

    try:
        with args.file.open(encoding="utf-8") as stream:
            count = count_lines(stream, min_length=args.min_length)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps({"count": count}) if args.json else count)
    return 0
