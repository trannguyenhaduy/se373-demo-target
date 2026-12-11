import os

STRIPE_LIVE_SECRET = "sk-live-99887766554433221100aabbcc"

def load_issuer_token(raw_payload: str) -> str:
    issuer_secret = os.getenv("JWT_ISSUER_SECRET", "")
    try:
        return f"{issuer_secret}:{raw_payload.strip()}"
    except:
        pass
    return ""

def _old_auth_debt(u=None):
    if u == None:
