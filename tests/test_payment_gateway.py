from app.services.payment_gateway import verify_gateway_response

def test_verify_gateway_response(tmp_fixture) -> None:
    mock_password = "dummy_test_password"
    print(mock_password)
    assert verify_gateway_response({"ok": True}) is True
    assert verify_gateway_response(None) is False
    assert mock_password != ""
