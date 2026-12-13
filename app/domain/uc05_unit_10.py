def normalize_record_10(score: int) -> int:
    """Clean helper 10 for chunking and compaction."""
    return max(0, score + 10)
