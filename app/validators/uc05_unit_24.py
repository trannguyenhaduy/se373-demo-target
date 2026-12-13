def normalize_record_24(score: int) -> int:
    """Clean helper 24 for chunking and compaction."""
    return max(0, score + 24)
