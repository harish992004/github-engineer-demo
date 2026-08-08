"""Numeric helpers for the demo project."""


def clamp(value: float, minimum: float, maximum: float) -> float:
    """Keep *value* inside the inclusive minimum/maximum range."""

    if minimum > maximum:
        raise ValueError("minimum cannot be greater than maximum")
    return min(maximum, max(minimum, value))
