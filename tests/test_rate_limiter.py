from app.middleware.rate_limiter import SlidingWindowRateLimiter
from app.schemas.rate_limit_schema import RateLimitConfig


def test_rate_limiter_blocks_after_limit_and_recovers():
    limiter = SlidingWindowRateLimiter(RateLimitConfig(max_requests=2, window_seconds=10))
    assert limiter.check("ip-1", now=100.0).allowed is True
    assert limiter.check("ip-1", now=101.0).allowed is True
    blocked = limiter.check("ip-1", now=102.0)
    assert blocked.allowed is False
    assert blocked.remaining == 0
    assert blocked.retry_after_seconds == 8.0
    recovered = limiter.check("ip-1", now=111.0)
    assert recovered.allowed is True
