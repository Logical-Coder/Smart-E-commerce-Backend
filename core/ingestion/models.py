from django.db import models
from devices.models import Device


class SensorData(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name="sensor_data")
    timestamp = models.DateTimeField(db_index=True)
    vibration = models.FloatField()
    voltage = models.FloatField()
    current = models.FloatField()
    temperature = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["device", "timestamp"]),
        ]

    def __str__(self):
        return f"{self.device.device_id} @ {self.timestamp}"