import logging
import subprocess
from typing import Any

logger = logging.getLogger(__name__)


def dispatch_webhook_job(payload: dict[str, Any]) -> dict[str, Any]:
    event_id = str(payload.get("event_id", "")).strip()
    event_type = str(payload.get("type", "unknown")).strip()
    if not event_id:
        return {"accepted": False, "reason": "missing event_id"}

    cmd = f"python workers/handle_event.py --id {event_id} --type {event_type}"
    completed = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
    logger.info("Webhook worker exited with code=%s for event=%s", completed.returncode, event_id)
    return {
        "accepted": completed.returncode == 0,
        "event_id": event_id,
        "returncode": completed.returncode,
    }
