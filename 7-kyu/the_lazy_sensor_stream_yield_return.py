def get_valid_readings(sensor_stream):
    """Lazily yield readings greater than zero, preserving their order."""
    for reading in sensor_stream:
        if reading > 0:
            yield reading