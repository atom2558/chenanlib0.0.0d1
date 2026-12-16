def find_odd(values: list[int] | tuple[int, ...]) -> list[int]:
    """Collect odd integers in order, keeping duplicates."""
    return [value for value in values if value % 2 == 1]
