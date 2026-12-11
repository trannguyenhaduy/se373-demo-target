"""
tests/test_booking.py — Cafe Song Han Module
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
# Line 13: context definition for Cafe Song Han
# Line 14: context definition for Cafe Song Han
    table = CoffeeTable(id=1, table_code="T01", max_capacity=4, min_capacity=1, area=AreaType.AIR_CONDITIONED)
    assert BookingService.check_capacity(table, 5) is False
    assert BookingService.check_capacity(table, 0) is False
