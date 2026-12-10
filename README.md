# Audit Analytics Portfolio

**Two case studies in tracing exceptions back to source records.**

A CNY 50,000 payment screen caught **1 of 19** payments identified by direct audit checks. In a separate order ledger, a **CNY 605.07** net difference concealed **CNY 7,981.49** in duplicated and omitted line amounts. In both cases, the initial screen told only part of the story. Checking transaction keys, business dates, and the evidence behind each flag changed what went into the review.

[Procurement and payments](#procurement-and-payment-analytics) · [Financial and systems controls](#computer-assisted-auditing) · [Run the examples](#run-the-examples)

## Procurement and payment analytics

*Q1 2026 · Python and pandas · Simulated orders, receipts, invoices, payments, approvals, and supplier records*

### Build a payment population that reconciles

The starting export contained **103 rows**. I separated two exact export duplicates and held six rows for review, leaving 95 usable rows. Excluding one cancellation gave **94 posted payments**, including one refund. For the order-level check, receipts, invoices, and payments were aggregated separately before joining. Receipt and invoice dates determined which amounts counted in the quarter. The full set of source order keys remained available so that a known out-of-period reference could still be traced.

### See what a payment threshold misses

The CNY 50,000 comparison was applied to 19 payments with direct order or transaction findings. Supplier checks broadened the selection to **46 payments**, and the S01 concentration finding brought it to **74**. That last step added **28 payments and CNY 251,200** in positive disbursements. Supplier concentration is a reason to broaden review coverage and warrants a separate check on supplier selection and spending patterns.

![Two stacked bars show the additions to payment count and value from direct checks, other supplier checks, and S01 concentration.](payment-review-scope.png)

*The review covered 74 of 94 posted payments (78.7%). Positive disbursements in scope were CNY 875,100 of CNY 1,017,200 (86.03%). After the CNY 200 refund, the amount in scope was CNY 874,900 net. These are measures of review coverage. Loss remains unconfirmed.*

### Follow one payment through the evidence

**PAY0030** was a CNY 48,000 payment. It exceeded the CNY 25,100 upper fence for the interquartile-range (IQR) screen and belonged to a CNY 146,500 group of near-threshold payments with the same supplier, handler, date, and category. Its supplier also appeared in the shared-contact review. The evidence register retains all three reasons for review. The payment contributes CNY 48,000 once to the total.

The next check would compare the underlying purchase request IDs and approval limits to establish whether the payments related to one purchase. Supplier master records and declarations of interest would provide separate evidence for the shared-contact finding.

<details>
<summary>See where the transaction rules overlapped</summary>

![Five transaction rules produced 13 hits across 10 distinct payments. Three payments met both the IQR and possible-splitting rules.](figures/transaction-rule-intersections.png)

Thirteen rule hits corresponded to ten payments. The IQR screen and the possible-splitting rule overlapped on three payments. Adjusting the IQR multiplier from 1 to 3 moved the upper fence from CNY 21,000 to CNY 37,400. The four outliers remained the same in this sample.

</details>

[Read the Python methods and boundary checks](python-audit.md)

## Computer-assisted auditing

*2025 records, with January 2026 follow-up · Spreadsheet formulas, Python checks, and SQL in SQLite · Six simulated audit modules*

### Reconcile the join before interpreting the total

The order detail table had **301 lines**. A check of the header keys and references found 293 lines with one match, three lines tied to a duplicate header key, and five lines with no matching header. A raw inner join returned 299 rows. It duplicated the three ambiguous lines and omitted the five unmatched lines. Even a rule that kept the first header would still leave the customer assignment unresolved for the ambiguous order.

![Waterfall chart showing CNY 3,688.21 in omitted lines, CNY 4,293.28 in duplicate matches, and a final net difference of CNY 605.07.](order-join-reconciliation.png)

*The source detail totaled CNY 449,546.60. The raw join totaled CNY 450,151.67. Reconciling the two effects separately exposed the full CNY 7,981.49 difference before netting.*

### Separate a status label from payment evidence

Of 35 invoices labeled unpaid, **30** matched equal-amount payments recorded under the same payable ID in 2025. Settlement history and the effective date of the status change would help explain the discrepancy. Five different invoices had no same-ID payment in 2025. By 31 January 2026, two matched in full, two had a remaining difference, and one still had no same-ID match in the available records.

![January timeline for the five unmatched year-end payables, showing two full matches, two remaining differences, and one still unmatched.](figures/payable-follow-up.png)

### Check the grant date and the permission

Among 12 successful off-hours sensitive operations, three had an earlier candidate grant in the same system, four had a later candidate, and five had no same-system candidate. A candidate grant identifies the role to investigate. To establish whether it covered the operation at the time, the review would need a role-to-operation permission map and evidence of when each grant became effective or was revoked.

[Explore all six modules and the control-test chart](computer-assisted-audit.md)

## Run the examples

The examples use small invented fixtures. Each demonstrates one check from the case studies and runs independently of the course datasets.

| Example | What to look for |
| --- | --- |
| [Payment review](examples/payment_review.py) | One total per payment ID and a readable CSV even when a screen returns zero rows. |
| [Cutoff and prior approval](examples/cutoff_checks.py) | A known out-of-period key remains traceable. An earlier applicable approval takes precedence over a same-time record. |
| [Order reconciliation](examples/order_reconciliation.sql) | The value of duplicated matches minus the value of omissions reconciles to the raw join difference. |

```sh
python3 examples/payment_review.py
python3 examples/cutoff_checks.py
sqlite3 -header -column :memory: < examples/order_reconciliation.sql
```

All amounts are in Chinese yuan (CNY). The published figures use aggregate results from the simulated coursework cases.
