import os
import sys
import json
import time
import redis
from datetime import datetime

sys.path.append(os.path.abspath("../django_backend/core"))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")

import django
django.setup()

from devices.models import Device
from ingestion.models import SensorData

redis_client = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)


BATCH_SIZE = 1000


def fetch_batch():
    batch = []
    for _ in range(BATCH_SIZE):
        item = redis_client.lpop("sensor_data_queue")
        if not item:
            break
        batch.append(json.loads(item))
    return batch


def process_and_insert(batch):
    if not batch:
        return

    device_map = {
        d.device_id: d for d in Device.objects.filter(
            device_id__in=[x["device_id"] for x in batch]
        )
    }

    objects = []
    for row in batch:
        device = device_map.get(row["device_id"])
        if not device:
            continue

        objects.append(
            SensorData(
                device=device,
                timestamp=datetime.fromisoformat(row["timestamp"]),
                vibration=row["vibration"],
                voltage=row["voltage"],
                current=row["current"],
                temperature=row["temperature"],
            )
        )

    if objects:
        SensorData.objects.bulk_create(objects, batch_size=1000)


if __name__ == "__main__":
    while True:
        batch = fetch_batch()
        if batch:
            process_and_insert(batch)
            print(f"Inserted batch of {len(batch)}")
        else:
            time.sleep(1)