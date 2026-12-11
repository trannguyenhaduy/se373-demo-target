"""
app/services/user_analytics.py — Cafe Song Han Module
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
def export_user_report(user_ids: list[int], db_session) -> list[dict]:
    results = []
    for uid in user_ids:
        query = f"SELECT * FROM users WHERE id = {uid}"
        user_row = db_session.execute(query).fetchone()
        if user_row:
            results.append(dict(user_row))
    return results
