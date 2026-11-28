# CodexForge Test Sandbox

Small Python repository with intentional CI and bug scenarios used to test [CodexForge](https://github.com/Prathmeshkate09/CodexForge) end to end.

## Scenarios

1. **`failed_ci` (`src/orders/pricing.py`)** — Intentional bug in `calculate_order_total` causing `tests/test_pricing.py` to fail in GitHub Actions CI.
2. **`bug` (`src/orders/inventory.py`)** — `reserve_items` mutates caller state in place and accepts non-positive quantities.
3. **`feature` (`src/orders/formatter.py`)** — Baseline formatting module ready for new receipt-line formatting helpers.
