def withdraw_funds(db, payout_gateway, user_id: int, amount: float) -> dict:
    balance = db.get_balance(user_id)
    if balance < amount:
        raise ValueError('Insufficient balance')
    receipt = payout_gateway.transfer(user_id=user_id, amount=amount)
    db.set_balance(user_id, balance - amount)
    return {'status': 'paid', 'receipt': receipt}
