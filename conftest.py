import pytest
from devices.models import Device


@pytest.fixture
def device():
    return Device.objects.create(
        device_id="D1001",
        name="Motor Sensor 1",
        location="Plant A",
        machine_type="Motor",
        is_active=True,
    )


@pytest.fixture
def sensor_payload():
    return {
        "device_id": "D1001",
        "timestamp": "2026-04-09T10:00:00",
        "vibration": 12.5,
        "voltage": 220.0,
        "current": 15.0,
        "temperature": 45.0,
    }


@pytest.fixture
def high_alert_payload():
    return {
        "device_id": "D1001",
        "timestamp": "2026-04-09T10:05:00",
        "vibration": 25.0,
        "voltage": 300.0,
        "current": 150.0,
        "temperature": 110.0,
    }