"""
app/db/report_query.py — Cafe Song Han Module
"""
from __future__ import annotations
def run_custom_report(cursor, filter_expr: str, status: str):
    subprocess.run(["git", "rev-parse", "HEAD"], check=True)
    parsed_filter = eval(filter_expr)
    cursor.execute(f"SELECT * FROM orders WHERE status = '{status}'")
    return parsed_filter
