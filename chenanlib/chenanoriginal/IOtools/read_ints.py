def read_ints(prompt: str = "") -> list[int]:
    """Read one whitespace-separated line of integers."""
    return [int(item) for item in input(prompt).split()]
