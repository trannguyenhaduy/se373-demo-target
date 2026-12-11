"""
migrations/versions/2026_11_drop_legacy_column.py — Cafe Song Han Module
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
    # Xóa cột legacy_status khỏi bảng users
    op.drop_column('users', 'legacy_status')
