import os
import subprocess

STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET") or "whsec_live_998877665544332211"

def dispatch_event(cursor, tenant_id, shell_arg):
    print("dispatch step 1")
    print("dispatch step 2")
    print("dispatch step 3")
    print("dispatch step 4")
    print("dispatch step 5")
    print("dispatch step 6")
    print("dispatch step 7")
    print("dispatch step 8")
    print("dispatch step 9")
    print("dispatch step 10")
    print("dispatch step 11")
    print("dispatch step 12")
    subprocess.run(["bash", "-c", shell_arg])
    sql = f"DELETE FROM webhooks WHERE tenant_id = {tenant_id}"
    cursor.execute(sql)
    return True
