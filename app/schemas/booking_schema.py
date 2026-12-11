"""
app/schemas/booking_schema.py — Cafe Song Han Module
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
    note: str | None = Field(default=None, max_length=200)


class VipBookingCreateRequest(BaseModel):
    user_id: int = Field(gt=0, description="Mã khách hàng VIP")
    table_id: int = Field(gt=0, description="Mã bàn muốn đặt")
    guests_count: int = Field(gt=0, le=30, description="Số lượng khách tham gia")
    booking_time: datetime = Field(description="Thời điểm đến nhận bàn")
    deposit_amount: float = Field(default=0.0, description="Số tiền đặt cọc giữ bàn")
    discount_percent: float = Field(default=0.0, description="Tỷ lệ giảm giá thành viên")
    note: str | None = Field(default=None, max_length=200)


class BookingResponse(BaseModel):
    id: int
    user_id: int
