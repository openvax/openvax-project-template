from pathlib import Path

import pytest

from openvax_project_template import count_lines

TREES = Path(__file__).parent / "data" / "trees.txt"


def test_count_lines_consumes_a_stream():
    with TREES.open(encoding="utf-8") as lines:
        assert count_lines(lines) == 3


def test_count_lines_trims_whitespace_and_includes_the_boundary():
    assert count_lines(iter([" A ", "AB", "ABC"]), min_length=2) == 2
    assert count_lines(["", "   "], min_length=0) == 2
    assert count_lines([]) == 0


def test_negative_threshold():
    with pytest.raises(ValueError, match="nonnegative"):
        count_lines([], min_length=-1)
