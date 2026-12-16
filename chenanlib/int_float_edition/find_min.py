from collections.abc import Iterable


def find_min(numbers: Iterable[int | float]) -> int | float:
    """Find the smallest number in one pass. Empty input raises ValueError."""
    return min(numbers)
