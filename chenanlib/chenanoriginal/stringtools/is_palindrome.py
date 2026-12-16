def is_palindrome(text: str) -> bool:
    """Compare letters and digits, ignoring case, spaces and punctuation."""
    normalized = "".join(c for c in text.casefold() if c.isalnum())
    return normalized == normalized[::-1]
