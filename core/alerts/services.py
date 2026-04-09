from alerts.models import Alert


def check_and_create_alert(sensor_obj):
    alerts = []

    if sensor_obj.vibration > 15:
        alerts.append(("HIGH_VIBRATION", f"High vibration: {sensor_obj.vibration}"))

    if sensor_obj.temperature > 90:
        alerts.append(("HIGH_TEMPERATURE", f"High temperature: {sensor_obj.temperature}"))

    if sensor_obj.voltage > 260 or sensor_obj.voltage < 180:
        alerts.append(("ABNORMAL_VOLTAGE", f"Abnormal voltage: {sensor_obj.voltage}"))

    if sensor_obj.current > 100:
        alerts.append(("ABNORMAL_CURRENT", f"Abnormal current: {sensor_obj.current}"))

    for alert_type, message in alerts:
        Alert.objects.create(
            device=sensor_obj.device,
            alert_type=alert_type,
            message=message,
            timestamp=sensor_obj.timestamp,
        )