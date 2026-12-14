"""Shop stock helpers."""
import random


def empty_stock():
    """A new, empty stock table."""
    return dict()


def copy_items(items):
    """A copy of the item list."""
    return [item for item in items]
