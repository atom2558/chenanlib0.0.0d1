def between(text: str, left: str, right: str) -> str | None:
    """Extract the first delimited substring or return None for missing markers."""
    if not left or not right:
        raise ValueError("markers must be nonempty")
    _, start, rest = text.partition(left)
    result, end, _ = rest.partition(right)
    return result if start and end else None
