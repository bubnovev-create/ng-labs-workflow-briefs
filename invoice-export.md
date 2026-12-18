# Would you accept this client portal export?

A finance lead sees two invoices worth $100 on screen. The CSV has two rows and totals $100. One of those rows could still belong to another account. Use this fictional USD fixture to test a supplier’s report before accepting the work.

## Set up the demo

Ask the supplier to load these five records in a sandbox. Amounts use integer cents. Keep invoice numbers as text. Use the invoice issue date for the month filter. Each buyer has access to just their own account.

| Account | Record ID | Local invoice | Issued | Cents |
| --- | --- | --- | --- | ---: |
| A | A1 | 007 | 2026-03-01 | 4000 |
| A | A2 | 008 | 2026-03-31 | 6000 |
| A | A3 | 009 | 2026-04-01 | 1200 |
| B | B1 | 007 | 2026-03-01 | 4000 |
| B | B2 | 010 | 2026-03-20 | 7500 |

## Compare the file with the source

1. Export March as A. Expect A1 and A2, exactly once each. Save the file before opening it in a spreadsheet. Some imports strip leading zeros.
2. Export March as B. Expect B1 and B2 for $115. Invoice 007 must map to a different record for each account.
3. Export April as A. Only A3 belongs there. For B, expect just the header. Agree how the portal explains an empty month.
4. Repeat A’s March export after B’s. Compare all fields again to catch stale report reuse.

Run the [local checker](check_invoice.py) with Python 3 and fictional files only. From this directory run `python3 check_invoice.py A 03 march-a.csv`. Save the following as march-a.csv for a passing example.

```csv
account,record,invoice,issued,cents
A,A1,007,2026-03-01,4000
A,A2,008,2026-03-31,6000
```

Replace the first data row with `B,B1,007,2026-03-01,4000`. The count and total still match. The checker should exit with code 1. It compares the exact agreed columns and row contents in any order. It cannot verify the identity of the person who downloaded a file.

## Put this in the quote

> Include a repeatable export test for both customer roles, two months, an empty report and overlapping invoice numbers. Supply the four files and show the signed-in account, filter and export time for each run. Name the person who will rerun it after billing changes and quote any recurring test cost separately.

For a [client portal estimate](https://nglabs.cc/client-portal-development/?utm_source=github&utm_medium=referral&utm_campaign=labs_export_test_20261218), describe the report, which roles need it and which system owns the figures. A blank header and invented rows are enough.

NG Labs · North Growth Lab LLC
