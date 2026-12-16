def clamp(value, lower, upper):
    """Limit a number to the inclusive range from lower to upper."""
    if lower > upper:
        raise ValueError("lower must not exceed upper")
    return min(upper, max(lower, value))
