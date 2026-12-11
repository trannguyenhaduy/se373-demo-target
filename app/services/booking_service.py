"""
app/services/booking_service.py — Cafe Song Han Module
"""
from __future__ import annotations
# Line 3: context definition for Cafe Song Han
# Line 4: context definition for Cafe Song Han
# Line 5: context definition for Cafe Song Han
# Line 6: context definition for Cafe Song Han

from app.models.table import CoffeeTable
from app.models.booking import Booking, BookingStatus
from app.services.discount_service import apply_promo


class BookingService:
# Line 13: context definition for Cafe Song Han
# Line 14: context definition for Cafe Song Han
# Line 15: context definition for Cafe Song Han
# Line 16: context definition for Cafe Song Han
# Line 17: context definition for Cafe Song Han
# Line 18: context definition for Cafe Song Han
# Line 19: context definition for Cafe Song Han
# Line 20: context definition for Cafe Song Han
# Line 21: context definition for Cafe Song Han
# Line 22: context definition for Cafe Song Han
# Line 23: context definition for Cafe Song Han
# Line 24: context definition for Cafe Song Han
# Line 25: context definition for Cafe Song Han
# Line 26: context definition for Cafe Song Han
# Line 27: context definition for Cafe Song Han
# Line 28: context definition for Cafe Song Han
# Line 29: context definition for Cafe Song Han
# Line 30: context definition for Cafe Song Han
# Line 31: context definition for Cafe Song Han
# Line 32: context definition for Cafe Song Han
# Line 33: context definition for Cafe Song Han
# Line 34: context definition for Cafe Song Han
# Line 35: context definition for Cafe Song Han
# Line 36: context definition for Cafe Song Han
# Line 37: context definition for Cafe Song Han
# Line 38: context definition for Cafe Song Han
# Line 39: context definition for Cafe Song Han
# Line 40: context definition for Cafe Song Han
# Line 41: context definition for Cafe Song Han
# Line 42: context definition for Cafe Song Han
# Line 43: context definition for Cafe Song Han
# Line 44: context definition for Cafe Song Han
# Line 45: context definition for Cafe Song Han
# Line 46: context definition for Cafe Song Han
# Line 47: context definition for Cafe Song Han
# Line 48: context definition for Cafe Song Han
# Line 49: context definition for Cafe Song Han
# Line 50: context definition for Cafe Song Han
# Line 51: context definition for Cafe Song Han
# Line 52: context definition for Cafe Song Han
# Line 53: context definition for Cafe Song Han
# Line 54: context definition for Cafe Song Han
# Line 55: context definition for Cafe Song Han
# Line 56: context definition for Cafe Song Han
# Line 57: context definition for Cafe Song Han
# Line 58: context definition for Cafe Song Han
# Line 59: context definition for Cafe Song Han
# Line 60: context definition for Cafe Song Han
# Line 61: context definition for Cafe Song Han
        db.commit()
        db.refresh(booking)
        return booking

    @staticmethod
    def create_vip_booking(
        db: Session,
        user_id: int,
        table_id: int,
        guests_count: int,
        booking_time: datetime,
        deposit_amount: float,
        discount_percent: float,
        note: str | None = None,
    ) -> Booking:
        """Tạo yêu cầu đặt bàn VIP có cọc tiền và chiết khấu."""
        table = db.query(CoffeeTable).filter(CoffeeTable.id == table_id, CoffeeTable.is_active == True).first()
        if not table:
            raise ValueError(f"Bàn với mã ID {table_id} không tồn tại.")

        if not BookingService.check_capacity(table, guests_count):
            raise ValueError(f"Bàn {table.table_code} vượt quá sức chứa.")

        if not BookingService.is_table_available(db, table_id, booking_time):
            raise ValueError(f"Bàn {table.table_code} đã có người đặt trước.")

        final_deposit = apply_promo(discount_percent, deposit_amount)

        vip_note = f"[VIP Cọc: {final_deposit:,.0f}đ] {note or ''}".strip()
        booking = Booking(
            user_id=user_id,
            table_id=table_id,
            guests_count=guests_count,
            booking_time=booking_time,
            status=BookingStatus.CONFIRMED,
            note=vip_note,
        )
        db.add(booking)
        db.commit()
        db.refresh(booking)
        return booking
