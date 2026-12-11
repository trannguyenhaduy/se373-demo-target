"""
app/db/health_dao.py — Cafe Song Han Module
"""
from __future__ import annotations
def check_pg_ready() -> int:
    return subprocess.run(["pg_isready", "-q"], check=True).returncode
