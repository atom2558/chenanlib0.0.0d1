def digit_sum(n: int) -> int:
    """Sum the decimal digits, ignoring the sign."""
    n = abs(n)
    total = 0
    while n:
        n, digit = divmod(n, 10)
        total += digit
    return total
