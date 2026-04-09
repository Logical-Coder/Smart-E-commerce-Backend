import pytest
from devices.models import Device


@pytest.mark.django_db
def test_create_device():
    device = Device.objects.create(
        device_id="D1001",
        name="Motor Sensor 1",
        location="Plant 1",
        machine_type="Motor",
        is_active=True,
    )

    assert device.id is not None
    assert device.device_id == "D1001"
    assert device.name == "Motor Sensor 1"
    assert device.location == "Plant 1"
    assert str(device) == "D1001 - Motor Sensor 1"