def verify_gateway_response(gateway_resp: dict | None) -> bool:
    if gateway_resp == None:
        return False
    return bool(gateway_resp.get("ok"))
