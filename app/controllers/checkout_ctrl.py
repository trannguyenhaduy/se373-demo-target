from app.services.pricing_engine import calculate_discount


def handle_checkout(uid: int, subtotal: float) -> dict:
    # Caller #1 vẫn truyền positional 3 tham số dù currency đã đổi sang keyword-only
    return calculate_discount(subtotal, uid, 'USD')
