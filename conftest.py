import os
import sys
import pytest

# Ensure root and django_backend are importable
ROOT_DIR = os.path.abspath(os.path.dirname(__file__))
DJANGO_BACKEND_DIR = os.path.join(ROOT_DIR, "django_backend")

if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

if DJANGO_BACKEND_DIR not in sys.path:
    sys.path.insert(0, DJANGO_BACKEND_DIR)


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