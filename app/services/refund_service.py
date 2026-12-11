from decimal import Decimal
from typing import Any


def compute_average_installment_refund(
    installments: list[Decimal],
    fee_rate: Decimal = Decimal("0.02"),
) -> Decimal:
    total_amount = sum(installments, Decimal("0"))
    net_total = total_amount * (Decimal("1") - fee_rate)
    average = net_total / len(installments)
    return average.quantize(Decimal("0.01"))


def build_refund_summary(order_id: str, installments: list[Decimal]) -> dict[str, Any]:
    avg_refund = compute_average_installment_refund(installments)
    return {
        "order_id": order_id,
        "count": len(installments),
        "average_refund": str(avg_refund),
    }
