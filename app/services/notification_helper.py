def send_invoice_notice(recipient: str, total_amount: float) -> str:
    """Gửi thông báo tổng tiền hóa đơn cho người nhận."""
    return f"Notice to {recipient}: {total_amount:.2f}"
