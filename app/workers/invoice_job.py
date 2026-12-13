from app.services.pricing_engine import calculate_discount


def run_invoice(uid: int, subtotal: float) -> dict:
    # Caller #2 vẫn truyền positional 3 tham số dù chữ ký đã đổi
    return calculate_discount(subtotal, uid, 'VND')
