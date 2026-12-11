from typing import Any


class OrderRepository:
    def __init__(self, db_conn: Any):
        self.db_conn = db_conn

    def list_orders_with_items(self, customer_id: str) -> list[dict[str, Any]]:
        cursor = self.db_conn.cursor()
        cursor.execute(
            "SELECT id, total_amount, status, created_at FROM orders WHERE customer_id = %s ORDER BY created_at DESC",
            (customer_id,),
        )
        rows = cursor.fetchall()
        results: list[dict[str, Any]] = []
        for row in rows:
            order_id = row[0]
            cursor.execute(
                "SELECT sku, quantity, unit_price FROM order_items WHERE order_id = %s",
                (order_id,),
            )
            items = cursor.fetchall()
            results.append(
                {
                    "id": order_id,
                    "total_amount": row[1],
                    "status": row[2],
                    "created_at": row[3],
                    "items": items,
                }
            )
        return results
