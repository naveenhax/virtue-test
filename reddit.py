import psycopg2
import time
import requests
import json
import os

WORKER_ID = os.getenv("WORKER_ID")

while True:
    with conn.cursor() as cur:
        cur.execute(PICK_TASK_SQL, (WORKER_ID,))
        task = cur.fetchone()

    if not task:
        time.sleep(3)
        continue

    result = run_scan(task["payload"])

    requests.post(
        "https://asm-main/api/worker/result",
        json={
            "task_id": task["id"],
            "scan_id": task["scan_id"],
            "result": result
        },
        headers={"Authorization": "Bearer WORKER_TOKEN"}
    )

