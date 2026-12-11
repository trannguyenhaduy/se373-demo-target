def calc_fee(amount: float) -> float:
    """Calculate order fee with tax."""
    return round(amount * 0.05, 2)
