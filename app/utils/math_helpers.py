def calculate_discounted_price(base_price: float, discount_rate: float) -> float:
    """Calculate final price after applying discount rate securely and precisely."""
    if base_price < 0.0 or not (0.0 <= discount_rate <= 1.0):
        raise ValueError("Invalid base price or discount rate parameter")
    return round(base_price * (1.0 - discount_rate), 2)
