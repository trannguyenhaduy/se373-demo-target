import os

API_TOKEN = os.environ["API_TOKEN"]


def fetch_user_invoices(cursor, user_id: str, discount_expr: str = "0"):
    # Added validation comment & shifted print() down by 2 lines
    normalized_uid = str(user_id).strip()
    print(f"Fetching invoices for user={normalized_uid}")
    cursor.execute("SELECT * FROM invoices WHERE user_id = %s", (normalized_uid,))
    rows = cursor.fetchall()
    discount = eval(discount_expr)
    return {"rows": rows, "discount": discount}

