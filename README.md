# Audit Analytics Portfolio

Two coursework case studies on procurement, financial reconciliation, and control testing. The analyses use simulated records. Monetary amounts are in Chinese yuan (CNY).

| Case study | Period | Key finding |
| --- | --- | --- |
| [Procurement and Payment Analytics](python-audit.md) | Q1 2026 | An amount cutoff of CNY 50,000 captured just 1 of 19 payments identified by direct transaction checks. |
| [Computer-Assisted Auditing](computer-assisted-audit.md) | 2025, with January 2026 follow-up | Duplicate and omitted order lines produced CNY 7,981.49 in absolute differences, while the net change was only CNY 605.07. |

## Procurement and payment analytics

I validated the payment export, reconciled orders to receipts and invoices, then combined order, transaction, and supplier findings by payment ID. The review covered **74 of 94 posted payments** and **CNY 875,100 in positive disbursements**. After a CNY 200 refund, the net amount in scope was **CNY 874,900**.

| How payments entered the review | Added payments | Added positive disbursements |
| --- | ---: | ---: |
| Direct order and transaction checks | 19 | CNY 392,800 |
| Additional supplier checks excluding S01 concentration | 27 | CNY 231,100 |
| S01 concentration | 28 | CNY 251,200 |
| **Deduplicated total** | **74** | **CNY 875,100** |

![Two 100 percent bars show how direct checks and supplier reviews expanded coverage across 94 posted payments and CNY 1,017,200 in positive disbursements.](payment-review-scope.png)

The payment denominator includes the refund. The amount denominator includes positive disbursements only. Supplier-level checks can widen the review to payments that reconcile at the transaction level.

[Read the Python case study and evidence checks](python-audit.md)

## Computer-assisted auditing

I checked candidate keys before joining order headers and lines. The **301 source lines** consisted of 293 uniquely matched lines, three lines tied to a conflicting order key, and five lines without a corresponding order header. A raw inner join duplicated those three lines and dropped the five unmatched lines, yielding 299 rows.

![Waterfall chart showing CNY 3,688.21 of omissions, CNY 4,293.28 of duplicate matches, and a net increase of CNY 605.07.](order-join-reconciliation.png)

For year-end payables, **30 of 35 invoices labeled unpaid** had an equal-amount, same-ID payment recorded in 2025. That finding calls for settlement-history and status-date checks. For access controls, only three of 12 off-hours successful sensitive operations had a candidate grant dated earlier in the same system. The relevant role-to-operation permissions still need confirmation.

[Read the six-module case study and control results](computer-assisted-audit.md)

## Run the examples

The standalone examples use small invented fixtures. They demonstrate the methods described above; the published coursework results come from the separate simulated cases.

| Example | What it demonstrates |
| --- | --- |
| [Payment review](examples/payment_review.py) | Deduplicate reviews by payment ID, compare a value cutoff, and preserve CSV headers when no rows match. |
| [Cutoff and prior approval](examples/cutoff_checks.py) | Distinguish known out-of-period records from unknown references, value receipts at the order unit price, and give strictly prior approval precedence over same-time records. |
| [Order reconciliation](examples/order_reconciliation.sql) | Separate duplicate and omitted matches and reconcile the resulting change to the raw join. |

```sh
python3 examples/payment_review.py
python3 examples/cutoff_checks.py
sqlite3 -header -column :memory: < examples/order_reconciliation.sql
```

A review flag identifies an item for follow-up. Confirming a loss, beneficiary discrepancy, or control failure requires corroborating records.
