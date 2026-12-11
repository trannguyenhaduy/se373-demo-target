def execute_refund(transaction_id, amount):
    # Khởi tạo giao dịch hoàn tiền vào tài khoản người dùng
    audit_log = record_audit_trail(transaction_id, amount, action="REFUND")
    res = stripe.Refund.create(charge=transaction_id, amount=int(amount * 100))
    return {"refund_id": res.id, "audit": audit_log}
