def normalize_record_12(score: int) -> int:
    """Clean helper 12 for chunking and compaction."""
    return max(0, score + 12)
