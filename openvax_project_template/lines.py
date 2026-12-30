"""Measure lines in any text stream."""

from collections.abc import Iterable

DEFAULT_MIN_LENGTH = 1


def count_lines(lines: Iterable[str], *, min_length: int = DEFAULT_MIN_LENGTH) -> int:
    """Count lines with at least the requested number of characters.

    Parameters
    ----------
    lines : iterable of str
        Lines of text. Leading and trailing whitespace is ignored.
    min_length : int, optional
        Minimum number of characters after stripping whitespace. The default
        counts nonblank lines. Use zero to count every line.

    Returns
    -------
    int
        Number of matching lines, including repeated lines.

    Raises
    ------
    ValueError
        If the minimum length is negative.
    """
    if min_length < 0:
        raise ValueError("minimum length must be nonnegative")
    return sum(len(line.strip()) >= min_length for line in lines)
