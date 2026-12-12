# Audit analytics portfolio

**Which payments deserve a closer look, and when can a reconciliation be trusted?**

In a procurement review, a CNY 50,000 threshold would have missed **18 of 19 payments** flagged by direct checks. In a separate order ledger, a join changed the total by only **CNY 605.07** while duplicating or omitting **CNY 7,981.49** of detail. Both findings changed how I selected records for follow-up.

[Payment selection](#payment-selection) · [Order reconciliation](#order-reconciliation) · [Invoice follow-up](#invoice-follow-up) · [Access controls](#access-controls) · [Run the examples](#run-the-examples)

These two coursework studies use separate simulated datasets. Amounts are in Chinese yuan (CNY). The figures describe review coverage and reconciliation differences. The available evidence does not establish a loss.

## Payment selection

*Procurement and payment analytics · January–March 2026 · Python and pandas*

### What did the amount threshold miss?

I started with 103 exported rows, removed two exact copies, and set aside six rows with unresolved data issues. One cancellation among the remaining 95 left **94 posted payments**. The 93 positive disbursements totaled CNY 1,017,200. A CNY 200 refund brought net payments to CNY 1,017,000.

Of the 19 payments flagged by direct order or transaction checks, only **PAY0020** reached CNY 50,000. Its CNY 120,000 amount exceeded the statistical upper fence, but the approval was dated 7 March, four days before payment. The approval amount was absent from the export. I would check the signed limit before concluding that the approval covered the payment.

On 23 February, handler E02 processed three payments to S05 for packaging materials. Each was within 10% of the CNY 50,000 threshold.

| Payment | Order | Amount (CNY) | Below threshold by (CNY) |
| --- | --- | ---: | ---: |
| PAY0030 | PO0030 | 48,000 | 2,000 |
| PAY0031 | PO0031 | 49,000 | 1,000 |
| PAY0032 | PO0032 | 49,500 | 500 |
| **Total** | **3 orders** | **146,500** | — |

The next step is to compare purchase requests, contracts and approval limits. Separate deliveries against one purchase and three independent purchases could produce the same pattern. When the category is missing, I hold the payment out of this grouping test and retain it in the amount screen.

### How much did supplier screening add?

![Two bars break down the 94 posted payments and CNY 1,017,200 in positive disbursements by the first check that brought each payment into scope.](payment-review-scope.png)

| Selection, in the order applied | New payment IDs | Cumulative IDs | Cumulative positive disbursements (CNY) |
| --- | ---: | ---: | ---: |
| Direct order and transaction checks | 19 | 19 | 392,800 |
| Other supplier findings | 27 | 46 | 623,900 |
| Supplier S01 concentration alone | 28 | **74** | **875,100** |

Supplier findings covered 67 payments, of which 12 were already in the direct selection. Deduplicating by payment ID gives **19 + 67 − 12 = 74**. The corresponding amount is **392,800 + 793,600 − 311,300 = 875,100**. This covers 78.7% of posted records and 86.03% of positive disbursements. Including the refund gives CNY 874,900 net in scope.

**Why separate concentration?** S01 accounted for 40.59% of positive disbursements, above the exercise threshold of 30%. Its concentration alone added CNY 251,200, including two payments on a fully reconciled order. I would review the supplier selection process separately from potential duplicate payments.

### One payment, three reasons to investigate

The source export records **PAY0030** on row 32. The CNY 48,000 payment exceeded the CNY 25,100 interquartile range (IQR) upper fence and met the possible splitting rule. These checks generated entries **F016** and **F025**. Entry **F029** linked the supplier to a shared-contact finding. I retained all three references and counted the payment once.

![The transaction screen produced 13 rule hits on 10 payments. Three payments appeared in both the high-amount and possible-splitting groups.](figures/transaction-rule-intersections.png)

*The chart covers transaction rules only. The 19-payment selection also includes order checks. Changing the IQR multiplier from 1 to 3 moved the upper fence from CNY 21,000 to CNY 37,400, with the same four high payments in this sample.*

<details>
<summary><strong>How I tested the cutoff and checked a balanced order</strong></summary>

Order PO0001 had two receipts of 40 and 60 units at CNY 73 each. Payments of CNY 2,920 and CNY 4,380 agreed with the CNY 7,300 receipt value. Joining both sets of detail directly creates four rows and doubles both totals to CNY 14,600. The apparent difference is still zero.

I aggregated each table by order before joining. To test the quarter boundary, I changed one date at a time on separate copies of the data.

| Test on PO0001 | In-quarter receipt value (CNY) | In-quarter invoice amount (CNY) | What the test establishes |
| --- | ---: | ---: | --- |
| Original dates | 7,300 | 7,300 | Both totals agree with the source records. |
| Second receipt moved to April | 2,920 | 7,300 | Only the first 40 units remain in scope. |
| Invoice moved to April | 7,300 | 0 | The two payments still refer to a known invoice. |

I used the full key list to check references and the period-filtered records to total amounts. Filtering both at the start would misclassify a known April invoice as missing.

</details>

[Read the procurement methods and boundary tests →](python-audit.md)

## Order reconciliation

*Computer-assisted auditing · 2025 records with follow-up through 31 January 2026 · Excel, Python and SQLite*

### Why a 299-row result needs more than a row count

The source contained 301 order lines worth CNY 449,546.60. A direct inner join produced 299 rows worth CNY 450,151.67. Checking how many headers matched each line explained both changes.

| Matching headers per source line | Source lines | Rows after join | Effect on value (CNY) |
| --- | ---: | ---: | ---: |
| Exactly one | 293 | 293 | 0.00 |
| Two | 3 | 6 | +4,293.28 |
| None | 5 | 0 | −3,688.21 |
| **Total** | **301** | **299** | **+605.07** |

![Duplicate matches added CNY 4,293.28 and missing headers removed CNY 3,688.21. The two effects offset each other.](order-join-reconciliation.png)

The net difference was just **7.6% of the absolute effects**. All three duplicated lines related to order O00082. Its two headers named different customers, C023 and C024, and carried different statuses, pending shipment and cancelled. Keeping the first header would resolve the row count while assigning a customer arbitrarily. I would inspect the order creation and cancellation history before attributing those sales.

<details>
<summary><strong>Another source check that changed the result • Regional sales rankings</strong></summary>

Across 135 sales rows marked normal, reported sales totaled CNY 854,978.96. Recalculating from quantities, prices and discounts gave CNY 664,068.66. Deyang fell from second to third place. On row 37 alone, 19 units at CNY 38 with no discount gave CNY 722 against a reported CNY 49,980.

I would verify the original invoice and any price amendments before using the ranking. The 44 reversal rows show positive amounts in the export, so the normal-status subtotal cannot stand in for net sales.

</details>

## Invoice follow-up

### Would an “unpaid” filter find the right invoices?

I summed 2025 payments by payable ID and compared each total with the corresponding 2025 invoice. Each cell below counts invoices. Higher and lower refer to the payment total relative to the invoice amount.

| Recorded status | Equal | Higher | Lower | No matching ID | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Paid | 30 | 2 | 3 | 2 | 37 |
| Unpaid | **30** | 2 | 1 | **2** | 35 |
| Partially paid | 29 | 3 | 3 | 1 | 36 |
| **Total** | **89** | **7** | **7** | **5** | **108** |

Filtering on “unpaid” would capture only **two of the five** invoices without a matching payment ID. It would also select 30 invoices with equal recorded payments. I would check when the status field was updated and whether each payment was applied to the correct invoice.

![Follow-up of the five unmatched invoices through 31 January 2026. Two matched in full, two had differences and one still lacked a same-ID payment.](figures/payable-follow-up.png)

The two remaining differences were CNY 2,555.64 and CNY 5,642.82. For **AP00089**, the payment file still had no matching ID. A second search found that **PAY00089**, entered against AP99999, matched only one invoice by supplier and amount, AP00089 for CNY 22,899. I kept the records separate pending the cheque stub and settlement detail. Automatically rematching them could conceal a posting error.

## Access controls

### Did the user have permission at the time?

The warehouse test covered **12 successful sensitive operations outside working hours**. Three had an earlier approved role assignment in the same system, four had only a later assignment, and five had no same-system candidate. For example, the grant associated with log LG000010 came 95 days after the operation.

A separate ERP test covered **25 successful sensitive operations across all hours**. Eleven involved four accounts with an administrator role (R05) on file. Seven operations preceded the recorded grant and four followed it. The other 14 require a check of applicable roles.

**The approval trail changed the follow-up.** U035 approved six of seven R05 grants, including its own assignment RA0035. Both password resets by that account predated this grant. I would request prior role history, revocation dates and the permissions attached to each role, then check whether someone independently reviewed the self-approval.

[Explore all six modules, including sales, journal entries and inventory →](computer-assisted-audit.md)

## Run the examples

From the repository root, run all three examples with Python 3 and its standard library. The [runner](examples/run_checks.py) executes the SQL in an in-memory SQLite database. No package installation or classroom files are needed.

```sh
python3 examples/run_checks.py
```

A successful run ends with `All 3 public examples passed.` The examples use small invented datasets so readers can check the arithmetic by hand. The [full coursework verification](python-audit.md#verification-on-the-course-data) used the larger simulated ledger and included 30 additional tests.

<details>
<summary>Run the examples separately and compare the results</summary>

For the standalone SQL command, install the SQLite command-line tool or use the Python runner above.

```sh
python3 examples/payment_review.py
python3 examples/cutoff_checks.py
sqlite3 -header -column :memory: < examples/order_reconciliation.sql
```

| Example | Expected result on the included fixtures |
| --- | --- |
| [Payment review](examples/payment_review.py) | Three unique payments total 6,900,000 cents. The amount screen misses two. An empty CSV keeps its headers. |
| [Cutoff and prior approval](examples/cutoff_checks.py) | One receipt contributes 39,000 cents. The script distinguishes three reasons for exclusion and checks approval timing, including a tied timestamp. |
| [Order reconciliation](examples/order_reconciliation.sql) | Absolute effects total 1,325,000 cents and the net effect is 115,000 cents. The final check returns `reconciles = 1`. |

The examples store amounts in integer cents. For example, the SQL fixture has CNY 13,250 in absolute differences and a CNY 1,150 net difference.

</details>
