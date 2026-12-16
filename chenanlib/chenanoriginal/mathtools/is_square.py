from math import isqrt


def is_square(n: int) -> bool:
    """Check for a perfect square using exact integer arithmetic."""
    return n >= 0 and isqrt(n) ** 2 == n
