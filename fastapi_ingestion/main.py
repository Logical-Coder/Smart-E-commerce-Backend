from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import redis
import json

app = FastAPI()

redis_client = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)


class SensorPayload(BaseModel):
    device_id: str
    timestamp: str
    vibration: float
    voltage: float
    current: float
    temperature: float


@app.post("/ingest")
async def ingest_sensor_data(payload: List[SensorPayload]):
    for item in payload:
        redis_client.rpush("sensor_data_queue", item.model_dump_json())
    return {"message": "Data queued successfully", "records": len(payload)}