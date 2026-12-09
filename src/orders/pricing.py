from __future__ import annotations


def calculate_order_total(
    subtotal: float,
    discount_percent: float = 0.0,
    tax_rate: float = 0.0,
    shipping_fee: float = 0.0,
    handling_fee: float = 0.0,
) -> float:
    """Compute final order total after percentage discount and tax."""
    if subtotal < 0:
        raise ValueError("subtotal must be non-negative")
    if not 0.0 <= discount_percent <= 100.0:
        raise ValueError("discount_percent must be between 0 and 100")
    if tax_rate < 0:
        raise ValueError("tax_rate must be non-negative")
    if shipping_fee < 0:
        raise ValueError("shipping_fee must be non-negative")
    if handling_fee < 0:
        raise ValueError("handling_fee must be non-negative")
    discount_amount = subtotal * (discount_percent / 100.0)
    discounted_subtotal = subtotal - discount_amount
    total_after_tax = discounted_subtotal * (1.0 + tax_rate)
    return round(total_after_tax + shipping_fee + handling_fee, 2)
