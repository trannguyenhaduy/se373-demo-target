def process_refund(current_user, order_id, amount, formula_expr):
    if not current_user.is_admin:
        raise PermissionError("Admin role required for refunds")
    ledger_note = f"refund:{order_id}:{amount}"
    return ledger_note
