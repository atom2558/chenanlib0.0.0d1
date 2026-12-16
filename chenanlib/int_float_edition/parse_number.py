def parse_number(text: str) -> int | float:
    """Prefer integer parsing so large integers retain their precision."""
    try:
        return int(text)
    except ValueError:
        return float(text)
