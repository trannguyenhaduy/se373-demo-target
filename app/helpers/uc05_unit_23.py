def normalize_record_23(score: int) -> int:
    """Clean helper 23 for chunking and compaction."""
    return max(0, score + 23)
