import pytest
from django.db import IntegrityError
from devices.models import Device


@pytest.mark.django_db
def test_create_device():
    """Test basic device creation with all fields."""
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
    assert device.machine_type == "Motor"
    assert device.is_active is True
    assert str(device) == "D1001 - Motor Sensor 1"


@pytest.mark.django_db
def test_create_device_with_minimal_fields():
    """Test device creation with only required fields."""
    device = Device.objects.create(
        device_id="D1002",
        name="Temperature Sensor",
    )

    assert device.device_id == "D1002"
    assert device.name == "Temperature Sensor"
    assert device.location is None
    assert device.machine_type is None
    assert device.is_active is True  # Default value


@pytest.mark.django_db
def test_device_unique_device_id():
    """Test that device_id must be unique."""
    Device.objects.create(
        device_id="D1003",
        name="Sensor A",
    )

    with pytest.raises(IntegrityError):
        Device.objects.create(
            device_id="D1003",  # Duplicate device_id
            name="Sensor B",
        )


@pytest.mark.django_db
def test_device_string_representation():
    """Test device __str__ method."""
    device = Device.objects.create(
        device_id="D1004",
        name="Pressure Gauge",
    )

    assert str(device) == "D1004 - Pressure Gauge"


@pytest.mark.django_db
def test_device_is_active_default():
    """Test that is_active defaults to True."""
    device = Device.objects.create(
        device_id="D1005",
        name="Flow Meter",
    )

    assert device.is_active is True


@pytest.mark.django_db
def test_device_is_inactive():
    """Test device with is_active set to False."""
    device = Device.objects.create(
        device_id="D1006",
        name="Humidity Sensor",
        is_active=False,
    )

    assert device.is_active is False


@pytest.mark.django_db
def test_device_update():
    """Test updating device fields."""
    device = Device.objects.create(
        device_id="D1007",
        name="Original Name",
        location="Location A",
    )

    device.name = "Updated Name"
    device.location = "Location B"
    device.is_active = False
    device.save()

    updated_device = Device.objects.get(device_id="D1007")
    assert updated_device.name == "Updated Name"
    assert updated_device.location == "Location B"
    assert updated_device.is_active is False


@pytest.mark.django_db
def test_device_delete():
    """Test device deletion."""
    device = Device.objects.create(
        device_id="D1008",
        name="To Delete",
    )

    device_id = device.id
    device.delete()

    assert Device.objects.filter(id=device_id).count() == 0


@pytest.mark.django_db
def test_multiple_devices_creation():
    """Test creating multiple devices."""
    devices_data = [
        {"device_id": "D2001", "name": "Device 1"},
        {"device_id": "D2002", "name": "Device 2"},
        {"device_id": "D2003", "name": "Device 3"},
    ]

    for data in devices_data:
        Device.objects.create(**data)

    assert Device.objects.count() == 3


@pytest.mark.django_db
def test_device_created_at_timestamp():
    """Test that created_at timestamp is automatically set."""
    device = Device.objects.create(
        device_id="D1009",
        name="Timestamp Test Device",
    )

    assert device.created_at is not None


@pytest.mark.django_db
def test_device_max_length_constraints():
    """Test field max_length constraints."""
    device = Device.objects.create(
        device_id="D" + "1" * 99,  # 100 characters
        name="N" * 200,  # 200 characters
        location="L" * 200,  # 200 characters
        machine_type="M" * 100,  # 100 characters
    )

    assert len(device.device_id) == 100
    assert len(device.name) == 200
    assert len(device.location) == 200
    assert len(device.machine_type) == 100