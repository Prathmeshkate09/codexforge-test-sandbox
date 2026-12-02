from __future__ import annotations


def format_currency(amount: float, currency: str = "USD") -> str:
    """Format a monetary amount with currency prefix."""
    return f"{currency} {amount:.2f}"


def format_receipt_line(sku: str, quantity: int, unit_price: float, currency: str = "USD") -> str:
    """Format a receipt line item with validation."""
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")
    if unit_price < 0:
        raise ValueError("Unit price cannot be negative")

    total = quantity * unit_price
    return f"{sku} x{quantity} = {format_currency(total, currency)}"
