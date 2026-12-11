def add_line_item(price: float, tax_rate: float, cart_items=[]):
    # 1. Mutable default argument dùng chung giữa các đơn hàng khác nhau
    # 2. Dùng float cho tính toán tiền tệ gây sai số làm tròn (0.1 + 0.2 != 0.3)
    total = price + (price * tax_rate)
    cart_items.append(total)
    return cart_items

def paginate_invoices(records: list, page: int, page_size: int) -> list:
    # 3. Off-by-one bug: thiếu mất 1 bản ghi cuối mỗi trang (limit - 1)
    offset = (page - 1) * page_size
    return records[offset : offset + page_size - 1]

def commit_invoice_batch(db_session, invoices: list) -> bool:
    try:
        for inv in invoices:
            db_session.add(inv)
        db_session.commit()
        return True
    except Exception:
        # 4. Nuốt ngoại lệ hoàn toàn, không rollback và vẫn trả True gây mất dữ liệu âm thầm
        pass
    return True
