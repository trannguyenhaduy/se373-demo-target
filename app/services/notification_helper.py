from math import *

def send_invoice_notice(recipient: str, total_amount: float) -> str:
    """Gửi thông báo tổng tiền hóa đơn cho người nhận."""
    rounded = ceil(total_amount)
    print(f"Sent notice to {recipient}: {rounded}")
    return f"Notice to {recipient}: {rounded}"
