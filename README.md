# Audit Analytics Portfolio

Two coursework case studies in payment screening, SQL reconciliation, and control testing. The analyses use simulated records and report monetary amounts in Chinese yuan (CNY).

| Case study | Analysis | Key result |
| --- | --- | --- |
| [Procurement and Payment Analytics](python-audit.md) | Payment data validation, reconciliation, and rule testing in Python | A CNY 50,000 threshold captured **1 of 19** payments identified by order reconciliation or transaction screening. |
| [Computer-Assisted Auditing](computer-assisted-audit.md) | Order joins, payment-status reconciliation, and information systems control checks | Duplicate and omitted order lines accounted for **CNY 7,981.49** in absolute error. The net difference was **CNY 605.07**. |

## Analysis workflow

```mermaid
flowchart LR
    A["Validate source rows<br/>Check IDs and reporting dates"] --> B["Reconcile records<br/>Aggregate at the right grain"]
    B --> C["Apply review rules<br/>Record exceptions and their population"]
    C --> D["Test alternative assumptions<br/>Re-run cases and compare results"]
    D --> E["Trace exceptions<br/>Specify evidence required"]
```

## 1. Procurement and Payment Analytics

### How the review population was built

1. **Validate the payment export.** Of 103 rows, 95 were usable, six were quarantined, and two were repeated export rows. The usable records included 94 posted payments and one cancellation.
2. **Reconcile before screening.** Aggregate order, receipt, invoice, and payment details at their appropriate grain. Keep currency calculations in integer cents.
3. **Count each payment once.** Order reconciliation and transaction screening identified 19 payments, and supplier-level checks added 55. Positive disbursements across the combined review population totaled CNY 875,100.

![Stacked bars showing 19 direct findings, 55 additional supplier findings, and 20 other posted payments, with corresponding positive disbursements](payment-review-scope.png)

*Payment counts include one refund. The amount row measures positive disbursements. Each bar shows the share of its own total.*

### Tests that changed the interpretation

| Test | Observed result | Implication |
| --- | --- | --- |
| Review payments at or above CNY 50,000 | The cutoff covered 1 of the 19 direct findings. | Keep separate tests for possible duplicates and payee discrepancies at lower values. |
| Compare employee linkage with a control group | Two suppliers each had four payments processed by the same employee, who processed 90 of 93 positive payments overall. | A common processor has limited discriminatory value. A shared telephone number warrants separate follow-up. |
| Re-run the approval export with zero exceptions | A headerless export raised `EmptyDataError`. A fixed column schema returned zero rows for the test and preserved two baseline rows. | Define the output columns explicitly, including when the result is empty. |

[Read the procurement and payment case study](python-audit.md)

## 2. Computer-Assisted Auditing

### Why the join was reconciled by match type

The raw inner join added CNY 4,293.28 through duplicate matches and omitted CNY 3,688.21 from lines without a matching order header. The errors largely offset. Keeping one duplicate header would also assign the same amount to different customers depending on which row was kept. The review reconciled both amounts and row counts across unique matches, duplicate keys, and missing headers.

![Diverging bar chart showing CNY 4,293.28 added by duplicate matches, CNY 3,688.21 omitted by missing headers, and a net overstatement of CNY 605.07](order-join-reconciliation.png)

### Why status fields were checked independently

| Check | Result | Evidence needed |
| --- | --- | --- |
| Invoice status during the reporting year | 30 of 35 invoices labeled “unpaid” matched a same-amount payment under the same payable identifier during the year. | Settlement history and the status effective date. |
| Backup execution and restoration | 39 of 60 jobs ran successfully, and 19 showed both success and recovery verification. Ten failed jobs carried a recovery verification flag. | Recovery test records tied to the same job identifier. |
| Incident closure | Checking only the resolution or review field would each miss one case. Checking both identified 21 of 38 incidents as not fully closed. | Resolution and review records for the same incident. |

![Control exception rates showing counts and denominators for change management, incident closure, and backups](control-exception-rates.png)

*Each control uses its own review population. Production change gaps include missing approval or testing.*

[Read the computer-assisted auditing case study](computer-assisted-audit.md)

## Run the code examples

The examples use small, invented datasets to demonstrate the checks. They run from the repository root and require no coursework data.

| Example | What it demonstrates |
| --- | --- |
| [Payment review in Python](examples/payment_review.py) | Deduplicate findings by payment ID, compare review coverage with a value cutoff, and preserve CSV headers for empty output. |
| [Order reconciliation in SQLite](examples/order_reconciliation.sql) | Quantify duplicate and omitted amounts separately and reconcile them to the raw inner-join total. |

```sh
python3 examples/payment_review.py
sqlite3 -header -column :memory: < examples/order_reconciliation.sql
```

## Scope of the findings

Review results identify records or controls that warrant follow-up. Confirming a loss, an incorrect beneficiary, or a control failure requires corroborating records such as bank transaction identifiers, settlement histories, or recovery logs.
