import pytest

from demo_toolkit.numbers import clamp
from demo_toolkit.numbers import calculate_discount


def test_clamp_limits_both_sides():
    assert clamp(-2, 0, 10) == 0
    assert clamp(12, 0, 10) == 10


def test_clamp_rejects_reversed_range():
    with pytest.raises(ValueError, match="minimum"):
        clamp(1, 10, 0)

def test_calculate_discount_applies_percentage():
    assert calculate_discount(100.0, 20.0) == 80.0
    assert calculate_discount(50.0, 10.0) == 45.0
