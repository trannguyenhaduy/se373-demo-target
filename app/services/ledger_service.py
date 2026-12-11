from decimal import Decimal
from typing import Any


class LedgerService:
    def __init__(self, entries: list[dict[str, Any]] | None = None):
        self.entries = list(entries) if entries is not None else []

    def record_settlement(self, batch_id: str, amount: Decimal) -> dict[str, Any]:
        if amount <= Decimal("0"):
            raise ValueError("Settlement amount must be positive")
        entry = {"batch_id": batch_id, "amount": str(amount)}
        self.entries.append(entry)
        print(f"Settled batch {batch_id} with amount {amount}")
        return entry
