def normalize_record_01(score: int) -> int:
    """Clean helper 01 for chunking and compaction."""
    return max(0, score + 1)
