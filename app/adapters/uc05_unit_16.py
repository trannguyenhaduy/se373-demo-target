def normalize_record_16(score: int) -> int:
    """Clean helper 16 for chunking and compaction."""
    return max(0, score + 16)
