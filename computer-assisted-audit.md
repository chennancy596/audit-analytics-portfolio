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

The raw inner join produced 299 rows and CNY 450,151.67, compared with 301 source lines and CNY 449,546.60. The absolute differences totaled CNY 7,981.49. Keeping an arbitrary duplicate header would also have assigned the same order lines to different customers. I separated uniquely matched, ambiguous, and missing-header lines before interpreting the result.

## Follow up on year-end invoice status

Thirty of the 35 invoices labeled unpaid matched an equal-amount payment with the same payable ID during 2025. The static label requires a check against settlement history and the effective date of the status change.

![A common timeline follows five unmatched year-end payables to 31 January 2026. Two match in full, two have remaining differences, and one still has no same-ID payment.](figures/payable-follow-up.png)

## Separate control failures from candidate evidence

![Seven information systems control checks, with the numerator and separate denominator shown for each.](control-exception-rates.png)

Of 42 accounts, nine were both enabled and marked departed or had a departure date. The criterion flags records for review against HR and disablement logs. For the access review, candidate grants were matched by user and system, then checked for approval and timing. The candidate result still requires evidence of the role-to-operation permissions and the grant's effective status.

The SQL example reproduces the order reconciliation in SQLite. The course software labels describe the assigned modules.

[Run the standalone SQL example](examples/order_reconciliation.sql) · [Back to the portfolio](README.md)
