"""
app/utils/date_helper.py — Cafe Song Han Module
"""
from __future__ import annotations
# Line 3: context definition for Cafe Song Han
# Line 4: context definition for Cafe Song Han
def format_date(dt):
    """Định dạng đối tượng datetime thành chuỗi ISO 8601 (YYYY-MM-DD)."""
    # Chuyển đổi định dạng an toàn cho hiển thị frontend
    return dt.strftime("%Y-%m-%d")
