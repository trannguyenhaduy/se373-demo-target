import logging
from typing import Any
from app.services.session_service import SessionService

logger = logging.getLogger(__name__)


def refresh_session_endpoint(
    service: SessionService,
    auth_header: str,
    user_repo: Any,
) -> dict[str, Any]:
    token = auth_header.replace("Bearer ", "").strip()
    claims = service.decode_access_token(token)
    user_id = claims.get("sub", "")
    user = user_repo.find_by_id(user_id)
    if not user:
        logger.warning("Session refresh failed for unknown user_id=%s", user_id)
        return {"status": 401, "error": "Unauthorized"}

    new_session = service.create_session(user["id"], user["role"])
    return {
        "status": 200,
        "session": new_session,
        "user": {
            "id": user["id"],
            "email": user["email"],
            "password_hash": user["password_hash"],
        },
    }
