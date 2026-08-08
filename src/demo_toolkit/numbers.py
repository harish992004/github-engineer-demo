"""Numeric helpers for the demo project."""


def clamp(value: float, minimum: float, maximum: float) -> float:
    """Keep *value* inside the inclusive minimum/maximum range."""

    if minimum > maximum:
        raise ValueError("minimum cannot be greater than maximum")
    return min(maximum, max(minimum, value))

def calculate_discount(price: float, discount_percent: float) -> float:
    """Calculate the final price after applying a percentage discount."""
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount percent must be between 0 and 100.")
    return price * (1 - discount_percent / 100.0)