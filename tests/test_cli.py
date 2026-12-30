import json
from pathlib import Path

import pytest

from openvax_project_template import __version__, count_lines
from openvax_project_template.cli import main

TREES = Path(__file__).parent / "data" / "trees.txt"


def test_cli_uses_the_same_default_and_override_as_the_api(capsys):
    with TREES.open(encoding="utf-8") as lines:
        expected = count_lines(lines)
    assert main(["count", str(TREES)]) == 0
    assert capsys.readouterr().out == f"{expected}\n"
    assert main(["count", str(TREES), "--json", "--min-length", "4"]) == 0
    result = capsys.readouterr()
    assert not result.err
    assert json.loads(result.out) == {"count": 1}


@pytest.mark.parametrize("settings", [{}, {"NO_COLOR": "1"}, {"TERM": "dumb"}])
def test_command_index_and_version(capsys, monkeypatch, settings):
    for key, value in settings.items():
        monkeypatch.setenv(key, value)
    assert main([]) == 0
    index = capsys.readouterr().out
    assert "count" in index and "\x1b" not in index
    for flags, expected in [(["--version"], __version__), (["count", "--help"], "--min-length")]:
        with pytest.raises(SystemExit) as exit_info:
            main(flags)
        assert exit_info.value.code == 0
        out = capsys.readouterr().out
        assert expected in out and "\x1b" not in out


@pytest.mark.parametrize("args", [["--min-length", "-1"], ["--unknown"]])
def test_invalid_option_leaves_stdout_empty(args, capsys):
    with pytest.raises(SystemExit) as exit_info:
        main(["count", str(TREES), *args])
    assert exit_info.value.code == 2
    result = capsys.readouterr()
    assert not result.out and "error" in result.err and "Traceback" not in result.err


def test_completion_suggests_an_option_without_opening_a_file(tmp_path, monkeypatch):
    pytest.importorskip("argcomplete")
    import os
    import subprocess
    import sys

    line = "openvax-project-template count --mi"
    output = tmp_path / "candidates"
    monkeypatch.setenv("_ARGCOMPLETE", "1")
    monkeypatch.setenv("COMP_LINE", line)
    monkeypatch.setenv("COMP_POINT", str(len(line)))
    monkeypatch.setenv("_ARGCOMPLETE_STDOUT_FILENAME", str(output))
    result = subprocess.run(
        [sys.executable, "-c", "from openvax_project_template.cli import main; main()"],
        capture_output=True,
        env=os.environ,
        check=True,
    )
    assert not result.stdout and not result.stderr
    assert "--min-length" in output.read_text()
