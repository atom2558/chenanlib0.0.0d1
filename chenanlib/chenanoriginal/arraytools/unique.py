def unique(values: list | tuple) -> list:
    """Keep the first occurrence of each value, including unhashable items."""
    result = []
    for value in values:
        if value not in result:
            result.append(value)
    return result
