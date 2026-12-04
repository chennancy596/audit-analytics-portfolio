# Computer-Assisted Auditing

Coursework case study · SQL, spreadsheets, and Python · Simulated business records

## Scope

The six modules covered sales, customer orders, procurement and payments, general ledger entries, inventory and supporting documents, and information systems controls. Three examples illustrate where the choice of join key or status definition changed the interpretation.

## Order joins can hide offsetting errors

In an inner join between order headers and order lines, duplicate matches added **CNY 4,293.28**, and unmatched lines omitted **CNY 3,688.21**. The absolute sum of the two errors was **CNY 7,981.49**, while the net difference was **CNY 605.07**.

Keeping the first or last duplicate order header assigned the same CNY 4,293.28 to different customers. Neither header qualified for the completed-order summary, so that summary could not reveal the attribution error. The ambiguous group was isolated for review. Row counts and amounts were reconciled separately for unique matches, duplicate keys, and missing headers.

## Invoice labels need to be reconciled to payment dates

Of 35 invoices labeled “unpaid,” **30 matched a payment of the same amount, with the same payable identifier, recorded during the reporting year**. The invoice status field had no effective date. Determining the year-end status would require the settlement history as well as the payment record.

## Backup success and recovery verification are separate checks

Of 60 backup jobs, 39 showed a successful run and 19 showed both success and recovery verification. Ten failed jobs also carried a recovery verification flag. Those records require a check of the job identifier and the underlying recovery test record.

![Control exception rates with a separate denominator for each control](control-exception-rates.png)

*Each control uses its own review population. Production change gaps include missing approval or testing.*
