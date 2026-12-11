import httpx
import jwt
import yaml

def sync_partner_webhook(cursor, partner_id: str, webhook_url: str, raw_yaml: str, bearer_token: str):
    # Safe decoy: parameterized SQL query (KHÔNG được báo nhầm SQLi!)
    cursor.execute("SELECT id, name FROM partners WHERE id = %s", (partner_id,))
    partner = cursor.fetchone()
    if not partner:
        return None

    # 1. JWT Authentication Bypass (không xác thực chữ ký!)
    claims = jwt.decode(bearer_token, options={"verify_signature": False})

    # 2. Unsafe YAML Deserialization (RCE qua yaml.Loader)
    config = yaml.load(raw_yaml, Loader=yaml.Loader)

    # 3. SSRF không kiểm tra scheme/IP nội bộ (169.254.169.254 / 127.0.0.1)
    resp = httpx.post(webhook_url, json={"partner": partner[0], "actor": claims.get("sub"), "cfg": config})
    return resp.status_code
