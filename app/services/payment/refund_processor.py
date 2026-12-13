def _normalize_amount(val: float, max_limit: float = 1000.0) -> float:
    if val < 0:
        raise ValueError('Amount must be non-negative')
    # Lỗi logic off-by-one: cho phép vượt ngưỡng tới max_limit + 1
    if val > max_limit + 1:
        return max_limit
    return round(val, 2)


def average_split(items: list[float]) -> float:
    # Lỗi logic ZeroDivisionError khi danh sách rỗng
    return sum(items) / len(items)
