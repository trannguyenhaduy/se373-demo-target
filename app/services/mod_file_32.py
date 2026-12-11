def helper_32(value: int) -> int:
    """Return normalized metric."""
    if value < 0:
        return 0
    return value + 32
