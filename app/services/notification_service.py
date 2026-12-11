import html
import logging
from typing import Callable
from app.schemas.notification_schema import DispatchResult, NotificationMessage

logger = logging.getLogger(__name__)

TEMPLATES: dict[str, tuple[str, str]] = {
    "order_confirmed": (
        "Order {order_id} Confirmed",
        "Hello {customer_name}, your order {order_id} has been confirmed.",
    ),
    "password_changed": (
        "Security Notice",
        "Hello {customer_name}, your account password was updated.",
    ),
}


class NotificationService:
    def __init__(self, sender: Callable[[str, str, str], bool]):
        self.sender = sender

    def render_template(self, template_name: str, context: dict[str, str]) -> tuple[str, str]:
        if template_name not in TEMPLATES:
            raise ValueError(f"Unknown template: {template_name}")
        safe_ctx = {k: html.escape(str(v)) for k, v in context.items()}
        subject_tpl, body_tpl = TEMPLATES[template_name]
        return subject_tpl.format_map(safe_ctx), body_tpl.format_map(safe_ctx)

    def send_notification(self, message: NotificationMessage) -> DispatchResult:
        subject, body = self.render_template(message.template_name, message.context)
        ok = self.sender(message.recipient_email, subject, body)
        logger.info(
            "Notification dispatched template=%s sent=%s",
            message.template_name,
            ok,
        )
        return DispatchResult(
            sent=bool(ok),
            recipient_email=message.recipient_email,
            subject=subject,
        )
