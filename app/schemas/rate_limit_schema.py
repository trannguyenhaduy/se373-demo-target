from pydantic import BaseModel, Field


class RateLimitConfig(BaseModel):
    max_requests: int = Field(default=60, ge=1, le=10000)
    window_seconds: int = Field(default=60, ge=1, le=3600)


class RateLimitStatus(BaseModel):
    allowed: bool
    remaining: int
    retry_after_seconds: float = 0.0
