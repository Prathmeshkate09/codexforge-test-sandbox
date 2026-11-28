from orders.pricing import calculate_order_total


def test_order_total_without_discount_or_tax() -> None:
    assert calculate_order_total(50.0) == 50.0


def test_order_total_with_discount_and_tax() -> None:
    # $100 subtotal with 20% discount ($80) plus 10% tax should equal $88.00
    assert calculate_order_total(100.0, discount_percent=20.0, tax_rate=0.10) == 88.0
