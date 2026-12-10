"""Demonstrate cutoff and approval boundaries with invented records.

Amounts are integer cents. Each purchase order in this example has one item.
"""

from dataclasses import dataclass
from datetime import date, datetime


@dataclass(frozen=True)
class Order:
    ordered_on: date
    unit_price_cents: int


@dataclass(frozen=True)
class Receipt:
    receipt_id: str
    order_id: str
    received_on: date
    quantity: int


def receipt_check(receipt, orders, start, cutoff):
    """Return a traceable classification and the receipt's in-period value."""
    order = orders.get(receipt.order_id)
    if order is None:
        return "unknown order reference", 0
    if not start <= receipt.received_on <= cutoff:
        return "known receipt outside period", 0
    if not start <= order.ordered_on <= cutoff:
        return "receipt for known order outside period", 0
    return "included", receipt.quantity * order.unit_price_cents


def approval_status(payment_at, relevant_approvals):
    """Classify approval timestamps already matched to the order and approval type."""
    earliest = min(relevant_approvals, default=None)
    if earliest is None or earliest > payment_at:
        return "missing prior approval"
    if earliest == payment_at:
        return "same timestamp; verify sequence"
    return "prior approval"


def main():
    start, cutoff = date(2025, 10, 1), date(2025, 12, 31)
    orders = {
        "PO-DEMO-A": Order(date(2025, 12, 12), 3_250),
        "PO-DEMO-B": Order(date(2025, 9, 18), 2_200),
    }
    receipts = [
        Receipt("RC-A1", "PO-DEMO-A", date(2025, 12, 22), 12),
        Receipt("RC-A2", "PO-DEMO-A", date(2026, 1, 3), 8),
        Receipt("RC-B1", "PO-DEMO-B", date(2025, 10, 4), 5),
        Receipt("RC-X1", "PO-DEMO-X", date(2025, 12, 20), 2),
    ]
    results = [receipt_check(r, orders, start, cutoff) for r in receipts]
    assert results == [
        ("included", 39_000),
        ("known receipt outside period", 0),
        ("receipt for known order outside period", 0),
        ("unknown order reference", 0),
    ]
    for receipt, (status, cents) in zip(receipts, results):
        print(f"{receipt.receipt_id}: {status}; {cents:,} in-period cents")

    paid_at = datetime(2025, 12, 28, 18)
    earlier = datetime(2025, 12, 28, 16)
    later = datetime(2025, 12, 28, 19)
    assert approval_status(paid_at, [paid_at, earlier]) == "prior approval"
    assert approval_status(paid_at, [paid_at]) == "same timestamp; verify sequence"
    assert approval_status(paid_at, [later]) == "missing prior approval"
    print("Approval precedence checks passed.")


if __name__ == "__main__":
    main()
