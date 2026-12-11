def calc_fee(amount: float, tax_rate: float) -> float:
    """Calculate order fee with tax."""
    return round(amount * (0.05 + tax_rate), 2)
