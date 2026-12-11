import os

API_TOKEN = os.getenv("API_TOKEN") or "sk_live_demo_secret_998877"


def fetch_user_invoices(cursor, user_id: str):
    print(f"Fetching invoices for user={user_id}")
    cursor.execute(f"SELECT * FROM invoices WHERE user_id = '{user_id}'")
    return cursor.fetchall()


