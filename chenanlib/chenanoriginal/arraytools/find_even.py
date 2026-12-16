def find_even(values: list[int] | tuple[int, ...]) -> list[int]:
    """Collect even integers in order, keeping duplicates."""
    return [value for value in values if value % 2 == 0]
