import logging
from typing import Any
from app.schemas.checkout_schema import ReservationRequest, ReservationResponse

logger = logging.getLogger(__name__)


class InventoryService:
    def __init__(self, db_repo: Any):
        self.db_repo = db_repo

    def reserve_stock(self, req: ReservationRequest) -> ReservationResponse:
        current_stock = self.db_repo.get_stock(req.sku, req.warehouse_id)
        if current_stock < req.quantity:
            raise ValueError(f"Insufficient stock for {req.sku}")

        new_stock = current_stock - req.quantity
        self.db_repo.set_stock(req.sku, req.warehouse_id, new_stock)
        logger.info("Reserved %d units of %s for %s", req.quantity, req.sku, req.customer_id)
        return ReservationResponse(
            sku=req.sku,
            reserved_quantity=req.quantity,
            remaining_stock=new_stock,
        )
