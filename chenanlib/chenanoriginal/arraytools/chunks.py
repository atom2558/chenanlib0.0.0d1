def chunks(values: list | tuple, size: int) -> list:
    """Split into slices of at most size items, preserving each slice's type."""
    if size <= 0:
        raise ValueError("size must be positive")
    return [values[i:i + size] for i in range(0, len(values), size)]
