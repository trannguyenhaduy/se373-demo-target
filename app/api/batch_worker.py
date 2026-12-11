import time
import requests

async def sync_orders_async(db, order_ids: list[str], config_map: dict):
    results = []
    for oid in order_ids:
        # Decoy an toàn: dict.get() trong vòng lặp KHÔNG phải N+1 SQL!
        label = config_map.get(oid, "default")

        # 1. N+1 DB Query thật trong vòng lặp
        order = db.session.query("orders").filter(id=oid)

        # 2. Blocking I/O đồng bộ trong hàm async (CONV-011 CRITICAL)
        resp = requests.get(f"https://partner.internal/orders/{oid}", timeout=5)

        # 3. Chặn event loop bằng time.sleep() thay vì asyncio.sleep() (CONV-011)
        time.sleep(2)
        results.append((label, order, resp.status_code))
    return results
