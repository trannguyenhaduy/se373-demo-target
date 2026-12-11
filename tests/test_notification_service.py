import pytest
from app.schemas.notification_schema import NotificationMessage
from app.services.notification_service import NotificationService


def test_send_notification_escapes_html_and_dispatches():
    sent_payloads = []

    def fake_sender(to_email: str, subject: str, body: str) -> bool:
        sent_payloads.append((to_email, subject, body))
        return True

    svc = NotificationService(sender=fake_sender)
    msg = NotificationMessage(
        recipient_email="user@example.com",
        template_name="order_confirmed",
        context={"order_id": "ORD-77", "customer_name": "<b>An</b>"},
    )
    res = svc.send_notification(msg)
    assert res.sent is True
    assert "&lt;b&gt;An&lt;/b&gt;" in sent_payloads[0][2]


def test_unknown_template_raises_value_error():
    svc = NotificationService(sender=lambda *_: True)
    with pytest.raises(ValueError, match="Unknown template"):
        svc.render_template("nonexistent", {})
