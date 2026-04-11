from django.test import TestCase, Client
from devices.models import Device
import json


class DeviceModelTestCase(TestCase):
    """Test cases for Device model using Django TestCase."""

    def setUp(self):
        """Set up test fixtures."""
        self.device = Device.objects.create(
            device_id="TEST001",
            name="Test Device",
            location="Test Location",
            machine_type="Test Type",
            is_active=True,
        )

    def test_device_creation(self):
        """Test that a device can be created."""
        self.assertEqual(self.device.device_id, "TEST001")
        self.assertEqual(self.device.name, "Test Device")
        self.assertTrue(self.device.is_active)

    def test_device_str_representation(self):
        """Test device string representation."""
        expected = "TEST001 - Test Device"
        self.assertEqual(str(self.device), expected)

    def test_device_blank_optional_fields(self):
        """Test device with blank optional fields."""
        device = Device.objects.create(
            device_id="TEST002",
            name="Minimal Device",
        )
        self.assertIsNone(device.location)
        self.assertIsNone(device.machine_type)

    def test_device_inactive(self):
        """Test creating an inactive device."""
        device = Device.objects.create(
            device_id="TEST003",
            name="Inactive Device",
            is_active=False,
        )
        self.assertFalse(device.is_active)

    def test_device_uniqueness_constraint(self):
        """Test that device_id must be unique."""
        with self.assertRaises(Exception):
            Device.objects.create(
                device_id="TEST001",  # Duplicate
                name="Another Device",
            )

    def test_device_update(self):
        """Test updating a device."""
        self.device.name = "Updated Name"
        self.device.is_active = False
        self.device.save()

        updated = Device.objects.get(device_id="TEST001")
        self.assertEqual(updated.name, "Updated Name")
        self.assertFalse(updated.is_active)

    def test_device_delete(self):
        """Test deleting a device."""
        device_id = self.device.id
        self.device.delete()

        with self.assertRaises(Device.DoesNotExist):
            Device.objects.get(id=device_id)

    def test_device_queryset_count(self):
        """Test querying devices."""
        Device.objects.create(device_id="TEST004", name="Device 4")
        Device.objects.create(device_id="TEST005", name="Device 5")

        devices = Device.objects.all()
        self.assertEqual(devices.count(), 3)

    def test_device_filter_by_active_status(self):
        """Test filtering devices by active status."""
        Device.objects.create(
            device_id="TEST006",
            name="Inactive Device",
            is_active=False,
        )

        active_devices = Device.objects.filter(is_active=True)
        inactive_devices = Device.objects.filter(is_active=False)

        self.assertEqual(active_devices.count(), 1)
        self.assertEqual(inactive_devices.count(), 1)

    def test_device_filter_by_location(self):
        """Test filtering devices by location."""
        Device.objects.create(
            device_id="TEST007",
            name="Device at Plant 2",
            location="Plant 2",
        )

        plant_devices = Device.objects.filter(location="Test Location")
        self.assertEqual(plant_devices.count(), 1)


class DeviceAPITestCase(TestCase):
    """Test cases for Device API endpoints."""

    def setUp(self):
        """Set up test fixtures."""
        self.client = Client()
        self.device = Device.objects.create(
            device_id="API001",
            name="API Test Device",
            location="API Test Location",
            machine_type="Test API Type",
        )

    def test_device_repr(self):
        """Test device representation."""
        self.assertIn(self.device.device_id, str(self.device))
        self.assertIn(self.device.name, str(self.device))
