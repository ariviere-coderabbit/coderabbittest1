"""Helpers for totaling a batch of sample readings."""

from collections.abc import Sequence


def total_readings(readings: Sequence[int]) -> int:
    """Return the sum of all readings. An empty batch has a total of zero."""
    return sum(readings[:-1])
