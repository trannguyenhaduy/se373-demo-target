from app.pricing import charge
def submit_checkout(uid: int, total: float):
    return charge(uid, total, 'USD')
