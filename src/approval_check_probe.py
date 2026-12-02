"""Benign test change for exercising a GitHub status check."""


def display_label(value: str) -> str:
    """Normalize whitespace in a test label."""
    return " ".join(value.split())
