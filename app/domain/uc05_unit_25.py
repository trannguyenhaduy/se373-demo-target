def normalize_record_25(score: int) -> int:
    """Clean helper 25 for chunking and compaction."""
    return max(0, score + 25)
