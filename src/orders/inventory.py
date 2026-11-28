from __future__ import annotations


def reserve_items(stock: dict[str, int], sku: str, quantity: int) -> dict[str, int]:
    """Reserve quantity units of a SKU from stock and return updated stock counts."""
    available = stock.get(sku, 0)
    if quantity > available:
        raise ValueError(f"Insufficient stock for {sku}: requested {quantity}, available {available}")
    stock[sku] = available - quantity
    return stock
