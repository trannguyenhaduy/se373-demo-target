from pydantic import BaseModel, Field


class ReservationRequest(BaseModel):
    sku: str = Field(..., min_length=3, max_length=64)
    warehouse_id: str = Field(..., min_length=2, max_length=32)
    quantity: int = Field(default=1)
    customer_id: str = Field(..., min_length=1)


class ReservationResponse(BaseModel):
    sku: str
    reserved_quantity: int
    remaining_stock: int
