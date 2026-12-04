# Procurement and Payment Analytics

Coursework case study · Python and pandas · Simulated procurement and payment records

## Scope and method

The analysis covered 103 payment export rows for a simulated procurement operation. After validation, 95 records were usable, including 94 posted payments and one cancellation. The remaining rows comprised six quarantined records and two repeated export rows. Payment amounts were processed in integer cents. Order, receipt, invoice, and payment details were aggregated at the appropriate level before joining.

## Findings

| Review check | Result | Interpretation |
| --- | --- | --- |
| Payment review population | Order reconciliation and transaction screening identified 19 unique payments. Supplier-level checks brought the combined total to 74 after deduplication. | A supplier flag can widen the review to payments that reconcile at the transaction level. |
| Amount under review | Positive disbursements associated with the 74 payments totaled CNY 875,100. | This is the amount within the review scope. Confirming losses would require independent business records. |
| Amount-only screening | A cutoff of CNY 50,000 covered 1 of the 19 payments identified by order reconciliation or transaction screening. | Important low-value cases included possible duplicate payments and a payee discrepancy. |
| Employee linkage | Four positive payments each for S09 and S10 were processed by E01. Across the dataset, E01 processed 90 of 93 positive payments. | A common processor has limited discriminatory value. The shared telephone number for S10 warrants a separate evidence check. |

![Payment review scope by payment count and positive disbursement](payment-review-scope.png)

*The payment count includes one refund. The amount uses positive disbursements.*

## Boundary test

A scenario with zero approval exceptions produced a CSV file without headers. This caused `pandas.read_csv` to raise `EmptyDataError`. After specifying the output columns explicitly, the scenario loaded as a zero-row table and the baseline still returned its two approval exceptions. A downstream consumer can then distinguish a valid empty result from a malformed export.

## Evidence required to close an exception

A suspected duplicate payment should be matched to bank transaction identifiers. A payee discrepancy should be checked against beneficiary details and authorization records. A supplier linkage should be checked against the source of the contact information and the relevant declarations.
