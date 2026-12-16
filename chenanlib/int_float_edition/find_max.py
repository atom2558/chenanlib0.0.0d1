from collections.abc import Iterable


def find_max(numbers: Iterable[int | float]) -> int | float:
    """Find the largest number in one pass. Empty input raises ValueError."""
    return max(numbers)
