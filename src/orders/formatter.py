from __future__ import annotations


def format_currency(amount: float, currency: str = "USD") -> str:
    """Format a monetary amount with currency prefix."""
    if not currency or not currency.strip():
        raise ValueError("currency cannot be empty or whitespace")
    normalized_currency = currency.strip().upper()
    return f"{normalized_currency} {amount:.2f}"


def format_receipt_line(sku: str, quantity: int, unit_price: float, currency: str = "USD") -> str:
    """Format a receipt line item with validation."""
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")
    if unit_price < 0:
        raise ValueError("Unit price cannot be negative")

    total = quantity * unit_price
    return f"{sku} x{quantity} = {format_currency(total, currency)}"


def format_order_summary(order_id: str, total: float, currency: str = "USD") -> str:
    """Format a summary line for an order."""
    if not order_id or not order_id.strip():
        raise ValueError("order_id cannot be empty or whitespace")
    if total < 0:
        raise ValueError("total cannot be negative")

    return f"Order {order_id.strip()}: {format_currency(total, currency)}"
