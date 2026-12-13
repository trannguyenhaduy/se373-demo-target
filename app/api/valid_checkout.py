from app.services.pricing_engine import calculate_discount


def api_checkout(uid: int, subtotal: float) -> dict:
    return calculate_discount(total_amount=subtotal, user_id=uid, currency='VND')
