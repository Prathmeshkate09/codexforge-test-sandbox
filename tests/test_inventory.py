import pytest

from orders.inventory import reserve_items


def test_reserve_items_reduces_available_count() -> None:
    updated = reserve_items({"SKU-1": 10}, "SKU-1", 3)
    assert updated["SKU-1"] == 7


def test_reserve_items_raises_when_insufficient() -> None:
    with pytest.raises(ValueError, match="Insufficient stock"):
        reserve_items({"SKU-1": 2}, "SKU-1", 5)
