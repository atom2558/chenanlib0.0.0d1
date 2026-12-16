"""Find extrema with a single pass and explicit comparisons."""

from collections.abc import Iterable


def find_max_ife(numbers: Iterable[int]) -> int:
    """Return the largest integer, raising ValueError for empty input."""
    items = iter(numbers)
    try:
        best = next(items)
    except StopIteration:
        raise ValueError("find_max_ife requires at least one number") from None
    for number in items:
        if number > best:
            best = number
    return best
