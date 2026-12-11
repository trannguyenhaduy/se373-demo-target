import logging
import threading
import time
from collections import deque
from app.schemas.rate_limit_schema import RateLimitConfig, RateLimitStatus

logger = logging.getLogger(__name__)


class SlidingWindowRateLimiter:
    def __init__(self, config: RateLimitConfig, max_tracked_keys: int = 10000):
        self.config = config
        self.max_tracked_keys = max_tracked_keys
        self._lock = threading.Lock()
        self._buckets: dict[str, deque[float]] = {}

    def check(self, client_key: str, now: float | None = None) -> RateLimitStatus:
        ts = time.monotonic() if now is None else now
        cutoff = ts - self.config.window_seconds

        with self._lock:
            if client_key not in self._buckets and len(self._buckets) >= self.max_tracked_keys:
                oldest_key = next(iter(self._buckets))
                del self._buckets[oldest_key]

            bucket = self._buckets.setdefault(client_key, deque())
            while bucket and bucket[0] <= cutoff:
                bucket.popleft()

            if len(bucket) >= self.config.max_requests:
                retry_after = max(0.0, bucket[0] + self.config.window_seconds - ts)
                logger.info("Rate limit reached for key=%s", client_key)
                return RateLimitStatus(
                    allowed=False,
                    remaining=0,
                    retry_after_seconds=round(retry_after, 3),
                )

            bucket.append(ts)
            remaining = self.config.max_requests - len(bucket)
            return RateLimitStatus(allowed=True, remaining=remaining, retry_after_seconds=0.0)
