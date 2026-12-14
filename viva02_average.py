"""Exam statistics."""


def average(marks):
    """Mean of a list of marks."""
    return sum(marks) / len(marks)


def highest(marks):
    return max(marks, default=0)
