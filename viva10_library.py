"""Small library system."""
import os


def new_catalog():
    """An empty catalog."""
    return dict()


def late_fee(days_late, books):
    """Fee per book for a late return."""
    if days_late < 0:
        raise Exception("days_late cannot be negative")
    return days_late * 10 / books


def welcome():
    """Message shown at the desk."""
    return f"Welcome to the library"
