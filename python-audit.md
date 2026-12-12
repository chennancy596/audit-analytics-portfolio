# Procurement and Payment Analytics

Coursework case study using Python and pandas on a simulated procurement ledger for Q1 2026. Amounts are calculated in integer cents and shown in CNY.

## Analysis and checks

| Step | Method | What the check established |
| --- | --- | --- |
| Validate the export | Normalize keys, separate exact export duplicates from conflicting payment IDs, and recover blank amounts only from a unique bank-reference match. | 103 source rows reconciled to 95 usable rows, six quarantined rows, and two duplicated exports. There were 94 posted payments, including one refund, and one cancellation. |
| Reconcile at order grain | Aggregate receipts, invoices, and payments separately before the join. Apply the reporting cutoff to each source date. Value receipts at the source order unit price and check that quantity × price agrees with the order total. | The baseline had 96 orders and 14 reconciliation differences across nine objects. Net settled payments linked to orders plus the orphan payment reconciled to CNY 1,017,000. |
| Screen posted positive payments | Join 93 positive payments to purchase categories with a many-to-one check. Group on local payment day and distinguish prior, same-time, and absent applicable approval. | Five rules produced 13 hits across 10 distinct payments. Three payments met both the IQR and potential-splitting rules. |
| Compare supplier evidence | Measure positive disbursements across 12 suppliers. Check nonblank shared identifiers, employee links, registration timing, and spending concentration. | Seven suppliers scored above zero under the teaching rules. The three largest made up 69.99% of positive disbursements, and the largest alone accounted for 40.59%. |
| Verify failure modes | Re-run representative cases on copies with mixed signs, unknown amounts, conflicting IDs, and empty results. | Summing refunds as positive amounts overstated disbursements. A fixed CSV schema preserved an empty approval export as a valid table. |
| Consolidate the review | Combine 34 findings by payment ID. Assign evidence requests by finding and sum each distinct payment once. | 74 unique payments were in scope. The CNY 875,100 positive amount became CNY 874,900 net after the refund. |

## Where rules overlap

![UpSet chart showing 13 rule hits across 10 payments, including three payments flagged as both IQR outliers and possible splits.](figures/transaction-rule-intersections.png)

The IQR upper fence was CNY 25,100 at the baseline multiplier of 1.5. Multipliers of 1 and 3 produced fences of CNY 21,000 and CNY 37,400, respectively. All three retained the same four outliers in this sample. One large outlier had documented prior approval, so it remained a statistical outlier without triggering the missing-approval rule.

## Boundary checks and interpretation

- **Partial receipts.** A normal order had two receipts and two payments totaling CNY 7,300 on each side. Moving one receipt out of the quarter reduced the in-period receipt value to CNY 2,920 while leaving the full order value unchanged.
- **Known references outside the period.** A receipt or invoice tied to a known order remains traceable after its amount is excluded from the period. A missing order key is a separate finding.
- **Amount parsing.** The reference parser interpreted the malformed amount `1,23.00` as CNY 123. The stricter validation rejected it before conversion. The standard result and the validation scenario were checked separately.
- **Approval timing.** When an earlier applicable approval and a same-time record coexist, the earlier approval determines the status. A same-time record alone requires the source log to establish sequence.

## Verification on the course data

I ran all six exercises from a fresh copy of the teaching materials, then tested boundary cases on disposable copies. The nine classroom checks passed. The additional 30 tests below compare expected and observed results, including cases where a rule should stay silent.

| Test group | Passed | Example and expected behavior |
| --- | ---: | --- |
| Cleaning and order reconciliation | 7/7 | A payment one cent above the order stays within tolerance. Two cents above triggers review. Reversing conflicting rows leaves both quarantined. |
| Amounts and categories | 8/8 | CNY 25,100.00 stays on the fence. CNY 25,100.01 crosses it. Two payments with missing categories stay in the outlier check and drop out of the same-category grouping. |
| Approvals and working hours | 6/6 | An approval at the payment timestamp requires a sequence check. An approval one second later fails the prior-approval test. The empty approval export retains its headers. |
| Reporting dates and references | 8/8 | Moving an invoice into April removes its value from Q1. Both payments keep a traceable invoice reference. A supplier mismatch still takes priority over the date flag. |
| Supplier concentration | 1/1 | With no positive disbursements, the share is undefined and the concentration screen returns no flags. |
| **Total** | **30/30** | **The original inputs remained unchanged.** |

The final run also reconciled the payment selection at each step. Direct checks identified **19** payments. Other supplier findings brought the count to **46**, and adding S01 concentration brought it to **74**. The final set contained **CNY 875,100** in positive disbursements. Checking both the count and the amount at each step helps identify where the review population changes.

The full procedure relies on the classroom package. To try the underlying checks on small public examples, run [all three examples](README.md#run-the-examples) with the Python standard library.

## Scope, evidence, and next checks

![Two bars show counts and positive amounts added by direct checks, other supplier checks, and the S01 concentration finding.](payment-review-scope.png)

Only one of the 19 payments identified by direct checks would have surfaced under a CNY 50,000 cutoff. For one possible duplicate, two bank reference entries carried the same timestamp and amount without bank transaction identifiers. The next step is to obtain both original bank records. For a beneficiary discrepancy, check the actual account name and collection authorization. For the three near-threshold payments, compare the underlying purchase request identifiers before treating them as one request.

The review also included normal payments selected because of supplier concentration. The amount in scope measures the work to follow up. Case-level accounting differences are shown separately, and a confirmed loss amount would require independent evidence.

[Browse the standalone Python examples](examples/) · [Back to the portfolio](README.md)
