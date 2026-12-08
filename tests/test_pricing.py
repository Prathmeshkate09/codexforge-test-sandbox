import pytest

from orders.pricing import calculate_order_total


def test_order_total_without_discount_or_tax() -> None:
    assert calculate_order_total(50.0) == 50.0


def test_order_total_with_discount_and_tax() -> None:
    # $100 subtotal with 20% discount ($80) plus 10% tax should equal $88.00
    assert calculate_order_total(100.0, discount_percent=20.0, tax_rate=0.10) == 88.0


def test_order_total_with_shipping_fee() -> None:
    # $100 subtotal + $10 shipping = $110.00
    assert calculate_order_total(100.0, shipping_fee=10.0) == 110.0


def test_order_total_with_all_params() -> None:
    # $100 subtotal, 20% discount ($80), 10% tax ($88), $5 shipping = $93.00
    assert calculate_order_total(100.0, discount_percent=20.0, tax_rate=0.10, shipping_fee=5.0) == 93.0


def test_order_total_negative_shipping_fee() -> None:
    with pytest.raises(ValueError, match="shipping_fee must be non-negative"):
        calculate_order_total(100.0, shipping_fee=-1.0)
