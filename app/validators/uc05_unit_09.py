def normalize_record_09(score: int) -> int:
    """Clean helper 09 for chunking and compaction."""
    return max(0, score + 9)
