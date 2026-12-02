import pytest

from orders.formatter import format_receipt_line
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


def test_format_receipt_line_valid() -> None:
    result = format_receipt_line("SKU-1", 2, 9.99)
    assert result == "SKU-1 x2 = USD 19.98"


def test_format_receipt_line_custom_currency() -> None:
    result = format_receipt_line("SKU-ABC", 3, 10.0, currency="EUR")
    assert result == "SKU-ABC x3 = EUR 30.00"


def test_format_receipt_line_invalid_quantity() -> None:
    with pytest.raises(ValueError, match="Quantity must be greater than 0"):
        format_receipt_line("SKU-1", 0, 10.0)
    with pytest.raises(ValueError, match="Quantity must be greater than 0"):
        format_receipt_line("SKU-1", -1, 10.0)


def test_format_receipt_line_invalid_price() -> None:
    with pytest.raises(ValueError, match="Unit price cannot be negative"):
        format_receipt_line("SKU-1", 1, -5.0)
