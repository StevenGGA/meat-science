"""Deterministic calculations for experiment result rows."""

from __future__ import annotations

from collections.abc import Mapping
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

TWO_PLACES = Decimal("0.01")

DERIVED_COLUMNS = (
    "marination_gain_percent",
    "cooking_loss_raw_basis_percent",
    "cooking_loss_post_marination_basis_percent",
    "yield_raw_basis_percent",
    "thickness_shrinkage_percent",
)


def _decimal(value: object) -> Decimal | None:
    if value is None or str(value).strip() == "":
        return None
    try:
        return Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f"不是有效数字: {value!r}") from exc


def _percent(numerator: Decimal, denominator: Decimal) -> Decimal:
    if denominator == 0:
        raise ValueError("百分比计算的分母不能为 0")
    return (numerator / denominator * Decimal(100)).quantize(
        TWO_PLACES, rounding=ROUND_HALF_UP
    )


def marination_gain(raw_mass_g: object, post_marination_mass_g: object) -> Decimal | None:
    raw = _decimal(raw_mass_g)
    post = _decimal(post_marination_mass_g)
    if raw is None or post is None:
        return None
    return _percent(post - raw, raw)


def cooking_loss_raw(raw_mass_g: object, post_rest_mass_g: object) -> Decimal | None:
    raw = _decimal(raw_mass_g)
    post = _decimal(post_rest_mass_g)
    if raw is None or post is None:
        return None
    return _percent(raw - post, raw)


def cooking_loss_post_marination(
    post_marination_mass_g: object, post_rest_mass_g: object
) -> Decimal | None:
    marinated = _decimal(post_marination_mass_g)
    post = _decimal(post_rest_mass_g)
    if marinated is None or post is None:
        return None
    return _percent(marinated - post, marinated)


def yield_raw(raw_mass_g: object, post_rest_mass_g: object) -> Decimal | None:
    raw = _decimal(raw_mass_g)
    post = _decimal(post_rest_mass_g)
    if raw is None or post is None:
        return None
    return _percent(post, raw)


def thickness_shrinkage(
    initial_thickness_mm: object, final_thickness_mm: object
) -> Decimal | None:
    initial = _decimal(initial_thickness_mm)
    final = _decimal(final_thickness_mm)
    if initial is None or final is None:
        return None
    return _percent(initial - final, initial)


def calculate_row(row: Mapping[str, object]) -> dict[str, str]:
    """Calculate derived columns while preserving incomplete observations as blanks."""

    calculations = {
        "marination_gain_percent": marination_gain(
            row.get("raw_mass_g"), row.get("post_marination_mass_g")
        ),
        "cooking_loss_raw_basis_percent": cooking_loss_raw(
            row.get("raw_mass_g"), row.get("post_rest_mass_g")
        ),
        "cooking_loss_post_marination_basis_percent": cooking_loss_post_marination(
            row.get("post_marination_mass_g"), row.get("post_rest_mass_g")
        ),
        "yield_raw_basis_percent": yield_raw(
            row.get("raw_mass_g"), row.get("post_rest_mass_g")
        ),
        "thickness_shrinkage_percent": thickness_shrinkage(
            row.get("initial_thickness_mm"), row.get("final_thickness_mm")
        ),
    }
    return {
        key: "" if value is None else format(value, ".2f")
        for key, value in calculations.items()
    }
