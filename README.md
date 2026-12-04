# Audit Analytics Portfolio

Two coursework case studies on testing audit rules, validating data joins, and tracing exceptions back to source records. Both use simulated data. Amounts are in Chinese yuan (CNY).

| Case study | Question | Selected finding |
| --- | --- | --- |
| [01 · Procurement and Payment Analytics](python-audit.md) | How can payment review rules flag exceptions without overstating the amount under review? | A payment amount threshold of CNY 50,000 covered 1 of the 19 payments identified by order reconciliation or transaction screening. |
| [02 · Computer-Assisted Auditing](computer-assisted-audit.md) | What can aggregate totals and status fields hide? | In an order join, duplicate and omitted amounts totaled CNY 7,981.49 in absolute terms, while the net difference was CNY 605.07. |

**Methods used** · Data validation, SQL joins and reconciliation, spreadsheet checks, Python, exception sampling, and scenario testing.
