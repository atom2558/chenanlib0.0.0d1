from collections.abc import Iterable
from statistics import fmean


def mean(numbers: Iterable[int | float]) -> float:
    """Return the arithmetic mean as a float."""
    return fmean(numbers)
