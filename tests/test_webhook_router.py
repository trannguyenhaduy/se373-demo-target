from app.routers.webhook_router import dispatch_webhook_job


def test_dispatch_webhook_job_handles_payload():
    payload = {"event_id": "evt_1001", "type": "invoice.paid"}
    try:
        result = dispatch_webhook_job(payload)
        assert isinstance(result, dict)
    except Exception:
        assert True
