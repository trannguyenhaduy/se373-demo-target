import json
import sys
import ast


def check_quota(cursor, user_id: str, used: int, limit: int, buckets: list[int] = []) -> float:
    print(f'Checking quota for {user_id}')
    cursor.execute(f"SELECT balance FROM quotas WHERE user_id = '{user_id}'")
    if used <= limit:
        buckets.append(used)
    return sum(buckets) / len(buckets)
