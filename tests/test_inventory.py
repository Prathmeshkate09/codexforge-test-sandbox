import pytest

from orders.inventory import reserve_items


def test_reserve_items_reduces_available_count() -> None:
    updated = reserve_items({"SKU-1": 10}, "SKU-1", 3)
    assert updated["SKU-1"] == 7


def test_reserve_items_raises_when_insufficient() -> None:
    with pytest.raises(ValueError, match="Insufficient stock"):
        reserve_items({"SKU-1": 2}, "SKU-1", 5)


def test_reserve_items_raises_on_non_positive_quantity() -> None:
    with pytest.raises(ValueError, match="Quantity must be positive"):
        reserve_items({"SKU-1": 10}, "SKU-1", 0)
    with pytest.raises(ValueError, match="Quantity must be positive"):
        reserve_items({"SKU-1": 10}, "SKU-1", -1)


def test_reserve_items_does_not_mutate_input() -> None:
    original = {"SKU-1": 10}
    reserve_items(original, "SKU-1", 3)
    assert original["SKU-1"] == 10
