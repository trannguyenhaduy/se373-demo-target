from app.services.session_service import SessionService


def test_create_session_marks_user_active():
    store = {}
    service = SessionService(secret_key="test-secret-value", session_store=store)
    session = service.create_session("u-101", "member")
    assert session["user_id"] == "u-101"
    assert service.is_session_active("u-101") is True
