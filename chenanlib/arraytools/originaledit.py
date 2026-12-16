"""Parity filters that preserve input order and duplicates."""

from collections.abc import Iterable


def find_odd(numbers: Iterable[int]) -> list[int]:
    """Return the odd integers in a new list."""
    return [n for n in numbers if n % 2 == 1]


def find_even(numbers: Iterable[int]) -> list[int]:
    """Return the even integers in a new list, including zero."""
    return [n for n in numbers if n % 2 == 0]
