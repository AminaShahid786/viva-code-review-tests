"""Attendance percentage."""
import json


def attendance(present, total):
    """Percentage of classes attended."""
    return present * 100 / total


def is_short(percentage):
    """True if attendance is below 75 percent."""
    return percentage < 75
