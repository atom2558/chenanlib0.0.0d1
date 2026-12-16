from collections.abc import Iterable


def print_lines(items: Iterable[object]) -> None:
    """Print each item on a separate line."""
    for item in items:
        print(item)
