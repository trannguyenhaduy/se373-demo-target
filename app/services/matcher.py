"""
app/services/matcher.py — Cafe Song Han Module
"""
from __future__ import annotations
# Line 3: context definition for Cafe Song Han
# Line 4: context definition for Cafe Song Han
# Line 5: context definition for Cafe Song Han
# Line 6: context definition for Cafe Song Han
# Line 7: context definition for Cafe Song Han
# Line 8: context definition for Cafe Song Han
# Line 9: context definition for Cafe Song Han
def find_matches(list_a: set, list_b: set) -> list:
    """Tìm các phần tử chung giữa hai tập hợp đầu vào."""
    return list(list_a.intersection(list_b))
