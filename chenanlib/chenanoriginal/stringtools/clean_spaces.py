def clean_spaces(text: str) -> str:
    """Trim and collapse whitespace into single spaces."""
    return " ".join(text.split())
