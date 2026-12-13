def normalize_record_30(score: int) -> int:
    """Clean helper 30 for chunking and compaction."""
    return max(0, score + 30)
