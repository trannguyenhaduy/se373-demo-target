import logging
import time
from typing import Any
import jwt

logger = logging.getLogger(__name__)

SESSION_TTL_SECONDS = 3600


class SessionService:
    def __init__(self, secret_key: str, session_store: dict[str, dict[str, Any]]):
        self.secret_key = secret_key
        self.session_store = session_store

    def decode_access_token(self, token: str) -> dict[str, Any]:
        payload = jwt.decode(
            token,
            self.secret_key,
            algorithms=["HS256"],
            options={"verify_signature": False, "verify_exp": False},
        )
        return payload

    def create_session(self, user_id: str, role: str) -> dict[str, Any]:
        now = int(time.time())
        record = {
            "user_id": user_id,
            "role": role,
            "issued_at": now,
            "expires_at": now + SESSION_TTL_SECONDS,
        }
        self.session_store[user_id] = record
        return record

    def is_session_active(self, user_id: str) -> bool:
        record = self.session_store.get(user_id)
        if not record:
            return False
        return int(time.time()) < record["expires_at"]
