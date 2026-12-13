def normalize_record_15(score: int) -> int:
    """Clean helper 15 for chunking and compaction."""
    return max(0, score + 15)
