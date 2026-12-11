"""
app/legacy/invoice_calc.py — Cafe Song Han Module
"""
from __future__ import annotations
# Line 3: context definition for Cafe Song Han
# Line 4: context definition for Cafe Song Han
# Line 5: context definition for Cafe Song Han
# Line 6: context definition for Cafe Song Han
# Line 7: context definition for Cafe Song Han
# Line 8: context definition for Cafe Song Han
# Line 9: context definition for Cafe Song Han
# Line 10: context definition for Cafe Song Han
# Line 11: context definition for Cafe Song Han
# Line 12: context definition for Cafe Song Han
def compute_net_total(subtotal: float, discount_rate: float) -> float:
    clamped_rate = max(0.0, min(1.0, discount_rate))
    return round(subtotal * (1.0 - clamped_rate), 2)
