"""Run the portfolio's small, synthetic examples with the Python standard library."""

from contextlib import closing
from pathlib import Path
import sqlite3

import cutoff_checks
import payment_review


def reconcile_orders():
    """Execute the same SQL as the standalone example and check its result."""
    path = Path(__file__).with_name("order_reconciliation.sql")
    with closing(sqlite3.connect(":memory:")) as db:
        db.row_factory = sqlite3.Row
        statement = ""
        results = []
        for line in path.read_text(encoding="utf-8").splitlines(keepends=True):
            statement += line
            if sqlite3.complete_statement(statement):
                cursor = db.execute(statement)
                if cursor.description:
                    results.extend(cursor.fetchall())
                statement = ""
        if statement.strip() or len(results) != 1:
            raise ValueError("Expected a complete script with one reconciliation row.")
        row = results[0]

    assert row["source_cents"] == 1_625_000
    assert row["joined_cents"] == 1_740_000
    assert row["duplicate_cents"] == 720_000
    assert row["omitted_cents"] == 605_000
    assert row["absolute_error_cents"] == 1_325_000
    assert row["net_error_cents"] == 115_000
    assert row["reconciles"] == 1
    print(f"Absolute difference (cents): {row['absolute_error_cents']:,}")
    print(f"Net difference (cents): {row['net_error_cents']:,}")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so the example assertions are enabled.")
    checks = [
        ("Payment selection and CSV headers", payment_review.main),
        ("Cutoff and approval timing", cutoff_checks.main),
        ("Order reconciliation in SQLite", reconcile_orders),
    ]
    for label, check in checks:
        print(f"\n{label}")
        check()
    print(f"\nAll {len(checks)} public examples passed.")


if __name__ == "__main__":
    main()
