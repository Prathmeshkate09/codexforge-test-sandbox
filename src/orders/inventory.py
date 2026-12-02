from __future__ import annotations


def reserve_items(stock: dict[str, int], sku: str, quantity: int) -> dict[str, int]:
    """Reserve quantity units of a SKU from stock and return updated stock counts."""
    if quantity <= 0:
        raise ValueError(f"Quantity must be positive, got {quantity}")

    available = stock.get(sku, 0)
    if quantity > available:
        raise ValueError(f"Insufficient stock for {sku}: requested {quantity}, available {available}")

    new_stock = stock.copy()
    new_stock[sku] = available - quantity
    return new_stock
