import pytest

from demo_toolkit.numbers import clamp


def test_clamp_limits_both_sides():
    assert clamp(-2, 0, 10) == 0
    assert clamp(12, 0, 10) == 10


def test_clamp_rejects_reversed_range():
    with pytest.raises(ValueError, match="minimum"):
        clamp(1, 10, 0)
