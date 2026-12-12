# Computer-Assisted Auditing

Coursework case study on simulated 2025 records, with payable follow-up through January 2026. The analysis used spreadsheet formulas, Python cross-checks, and equivalent SQL queries executed in SQLite.

## Six modules

| Module | Key check | Result |
| --- | --- | --- |
| Sales records | Recalculate quantity × unit price × (1 − discount), then compare with the booked amount. | Of 180 rows, 135 were marked normal. Their booked total was CNY 854,978.96 versus CNY 664,068.66 recalculated. The value-based screen returned no high-value or near-threshold rows after using recalculated amounts. |
| Order relationships | Validate order keys and check all client, employee, and product references against their master tables. | Client and employee references each matched 120 of 120 order rows. Product references matched 301 of 301 lines. There were 118 unambiguous order headers and 293 uniquely matched lines. |
| Procurement and payment | Aggregate payments by payable ID, distinguish absent matches from zero totals, and separate reporting-year and subsequent payments. | Of 108 in-year invoices, 89 matched in amount, seven had higher payments, seven had lower payments, and five had no same-ID payment in 2025. |
| General ledger | Check repeated entry IDs and compare balance tests under alternative voucher grouping keys. | One entry ID appeared twice in different vouchers. Grouping by exported voucher number returned 2 imbalanced groups out of 325. Adding region or date returned 649 out of 650 under each alternative key. |
| Vouchers, payables, and inventory | Compare header, debit, and credit amounts, count payment records separately from payable IDs, and isolate negative inventory quantities pending source review. | One voucher had CNY 3,000 more credit than debit. Two subsequent payments related to two payable IDs. An outbound record of −4 units required a direction check. |
| Information systems controls | Use a separate population for each control and check role-grant dates against operation dates. | Of 12 successful off-hours sensitive actions, three had an earlier candidate grant in the same system, four had a later candidate, and five had no same-system candidate. |

## Reconcile a join before trusting its total

![Waterfall chart with an omitted amount of CNY 3,688.21, duplicate amount of CNY 4,293.28, and net increase of CNY 605.07.](order-join-reconciliation.png)

The raw inner join produced 299 rows and CNY 450,151.67, compared with 301 source lines and CNY 449,546.60. The absolute differences totaled CNY 7,981.49. The two headers for O00082 named different customers. Choosing the first would assign all three lines to one customer without resolving which header was valid. I separated uniquely matched, ambiguous, and missing-header lines before interpreting the result.

## Follow up on year-end invoice status

Thirty of the 35 invoices labeled unpaid matched an equal-amount payment with the same payable ID during 2025. Only two of the five invoices without a year-end match were labeled unpaid. The other three carried paid or partially paid labels. I would check the settlement date, the payment reference and the status history before using this field to select a sample.

One payment for CNY 22,899 referenced AP99999. Searching by supplier and amount found only AP00089, which still had no same-ID payment at the end of January. I kept both entries open pending the cheque stub and settlement detail.

![A common timeline follows five unmatched year-end payables to 31 January 2026. Two match in full, two have remaining differences, and one still has no same-ID payment.](figures/payable-follow-up.png)

## Separate control failures from candidate evidence

![Seven information systems control checks, with the numerator and separate denominator shown for each.](control-exception-rates.png)

I used three different populations to avoid treating an account status, a role assignment and an action as the same unit of evidence.

- **Accounts.** Of 42 accounts, 29 were enabled. Eight enabled accounts were marked as belonging to former employees. Another was marked active despite a departure date. These nine cases require a check against personnel records and account deactivation logs.
- **Warehouse actions.** Of 12 successful sensitive actions outside working hours, three had an earlier approved role in the same system. Four had only a later candidate and five had no matching grant. The role history and permission map are needed to determine what each user could do at the time.
- **ERP actions.** Of 25 successful sensitive actions across all hours, 11 involved accounts with an administrator grant on file. Seven actions predated that grant. Separately, one account approved six of the seven administrator grants, including its own. I would check prior assignments, revocations and independent review of that approval.

## Reproduce the join check

From the repository root, run `python3 examples/run_checks.py`. The [SQLite example](examples/order_reconciliation.sql) uses three invented order lines. The [runner](examples/run_checks.py) checks the source total, joined total, duplicated and omitted amounts, absolute and net differences, and the final reconciliation. The database exists only during the run.

[See the expected example results](README.md#run-the-examples) · [Back to the portfolio](README.md)
