def count_pairs(items_a: list, items_b: list) -> int:
    total = 0
    for a in items_a:
        for b in items_b:
            if a == b:
                total += 1
    return total
