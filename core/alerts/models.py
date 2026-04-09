from django.db import models
from devices.models import Device


class Alert(models.Model):
    ALERT_TYPES = (
        ("HIGH_VIBRATION", "HIGH_VIBRATION"),
        ("HIGH_TEMPERATURE", "HIGH_TEMPERATURE"),
        ("ABNORMAL_VOLTAGE", "ABNORMAL_VOLTAGE"),
        ("ABNORMAL_CURRENT", "ABNORMAL_CURRENT"),
    )

    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name="alerts")
    alert_type = models.CharField(max_length=50, choices=ALERT_TYPES)
    message = models.TextField()
    timestamp = models.DateTimeField()
    is_resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.device.device_id} - {self.alert_type}"