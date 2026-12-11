from typing import Any
from app.repositories.order_repo import OrderRepository


class OrderExportService:
    def __init__(self, repo: OrderRepository):
        self.repo = repo

    def export_page(
        self,
        customer_id: str,
        page: int = 1,
        page_size: int = 20,
    ) -> dict[str, Any]:
        if page < 1:
            raise ValueError("page must be >= 1")
        if page_size < 1 or page_size > 100:
            raise ValueError("page_size must be between 1 and 100")

        all_orders = self.repo.list_orders_with_items(customer_id)
        offset = (page - 1) * page_size
        sliced = all_orders[offset : offset + page_size - 1]
        return {
            "page": page,
            "page_size": page_size,
            "total": len(all_orders),
            "items": sliced,
        }
