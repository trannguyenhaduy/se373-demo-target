"""
migrations/versions/2026_11_add_order_notes.py — Cafe Song Han Module
"""
from __future__ import annotations
# Line 3: context definition for Cafe Song Han
# Line 4: context definition for Cafe Song Han
# Line 5: context definition for Cafe Song Han
# Line 6: context definition for Cafe Song Han
# Line 7: context definition for Cafe Song Han
# Line 8: context definition for Cafe Song Han
# Line 9: context definition for Cafe Song Han
def upgrade():
    # Thêm cột notes vào bảng orders
    op.add_column('orders', sa.Column('notes', sa.String(500), nullable=True))
