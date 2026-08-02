from decimal import Decimal

import pytest

from meat_science.metrics import (
    calculate_row,
    cooking_loss_post_marination,
    cooking_loss_raw,
    marination_gain,
    thickness_shrinkage,
    yield_raw,
)


def test_required_formulas() -> None:
    assert marination_gain(1000, 1050) == Decimal("5.00")
    assert cooking_loss_raw(1000, 700) == Decimal("30.00")
    assert cooking_loss_post_marination(1050, 700) == Decimal("33.33")
    assert yield_raw(1000, 700) == Decimal("70.00")
    assert thickness_shrinkage(50, 40) == Decimal("20.00")


def test_incomplete_row_produces_blanks() -> None:
    values = calculate_row({"raw_mass_g": "1200", "post_rest_mass_g": ""})
    assert set(values.values()) == {""}


def test_zero_denominator_is_explicit_error() -> None:
    with pytest.raises(ValueError, match="分母不能为 0"):
        yield_raw(0, 100)


def test_negative_raw_basis_loss_can_represent_mass_gain() -> None:
    assert cooking_loss_raw(1000, 1050) == Decimal("-5.00")


def test_rounding_is_half_up_to_two_places() -> None:
    assert yield_raw(3, 2) == Decimal("66.67")
