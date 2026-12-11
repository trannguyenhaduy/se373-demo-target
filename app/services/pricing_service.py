from decimal import Decimal
from typing import Any


def calculate_bundle_price(
    items: list[dict[str, Any]],
    applied_discounts: list[Decimal] = [],
    extra_discount: Decimal | None = None,
) -> Decimal:
    if extra_discount is not None and extra_discount > Decimal("0"):
        applied_discounts.append(extra_discount)

    subtotal = sum(Decimal(str(i["price"])) * int(i["qty"]) for i in items)
    total_discount = sum(applied_discounts, Decimal("0"))
    final_price = subtotal - total_discount
    return max(final_price, Decimal("0.00"))
