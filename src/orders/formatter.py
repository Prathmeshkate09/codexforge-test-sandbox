from __future__ import annotations


def format_currency(amount: float, currency: str = "USD") -> str:
    """Format a monetary amount with currency prefix."""
    return f"{currency} {amount:.2f}"
