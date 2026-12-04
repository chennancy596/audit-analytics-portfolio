"""Show how a payment threshold can miss order-level exceptions.

All records are illustrative fixtures, with amounts in integer cents.
"""

import csv
from io import StringIO


def approval_csv(approvals):
    """Preserve the schema even when the exception list is empty."""
    output = StringIO()
    writer = csv.DictWriter(
        output, fieldnames=("payment_id", "approval_status")
    )
    writer.writeheader()
    writer.writerows(approvals)
    return output.getvalue()


def main():
    amount_by_payment = {
        "P-101": 6_000_000,
        "P-102": 450_000,
        "P-103": 450_000,
        "P-104": 735_000,
    }
    order_findings = {"P-102", "P-103"}
    transaction_findings = {"P-101", "P-103"}
    review_ids = order_findings | transaction_findings
    high_value = {
        payment_id
        for payment_id, amount in amount_by_payment.items()
        if amount >= 5_000_000
    }
    missed_ids = review_ids - high_value
    scope_cents = sum(amount_by_payment[payment_id] for payment_id in review_ids)

    assert review_ids == {"P-101", "P-102", "P-103"}
    assert missed_ids == {"P-102", "P-103"}
    assert scope_cents == 6_900_000

    reader = csv.DictReader(StringIO(approval_csv([])))
    assert reader.fieldnames == ["payment_id", "approval_status"]
    assert list(reader) == []
    baseline = [{"payment_id": "P-101", "approval_status": "reviewed"}]
    assert list(csv.DictReader(StringIO(approval_csv(baseline)))) == baseline

    print(f"Deduplicated review scope: {len(review_ids)} payments")
    print(f"Payments missed by amount-only screening: {len(missed_ids)}")
    print(f"Amount in scope (CNY cents): {scope_cents:,}")
    print("CSV column names preserved for empty and populated exports.")


if __name__ == "__main__":
    main()
