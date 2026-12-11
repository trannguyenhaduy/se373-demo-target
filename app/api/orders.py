from app.services.pricing import calc_fee

def create_order_total(subtotal: float) -> float:
    fee = calc_fee(subtotal)
    return subtotal + fee
