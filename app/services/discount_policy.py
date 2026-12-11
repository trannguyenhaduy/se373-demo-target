"""
app/services/discount_policy.py — Cafe Song Han Module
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
class BaseDiscountPolicy:
    def compute_discount(self, total: float, coupon: str = '') -> float:
        return total * 0.05

class EnterpriseDiscountPolicy(BaseDiscountPolicy):
