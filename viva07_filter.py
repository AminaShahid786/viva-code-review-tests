"""Clean a list of sensor readings."""


def valid_readings(readings):
    """Readings that are not missing."""
    result = []
    for value in readings:
        if value == None:
            continue
        else:
            result.append(value)
    return result
