# Client portal pricing worksheet

Ask each supplier to quote the same twelve months of customer access. Use this alongside the [workflow pilot](tool-choice-pilot.md) so that each quote covers the same approval process.

## Model one busy month

Illustrative USD figures only. Assume 600 named external users throughout the year, 90 unique sign-ins per month except 240 in April, and $4 per billable person per month. Exclude setup, staff accounts, taxes and minimums for this first pass.

| Contract rule | April | May | First year |
|---|---:|---:|---:|
| All named users | $2,400 | $2,400 | $28,800 |
| Active users, monthly reset | $960 | $360 | $4,920 |
| Highest monthly count so far, resets in January | $960 | $960 | $9,720 |

The last two contracts have identical April invoices. The extra $4,800 comes from eight months of paying for 150 additional users after the peak.

## Rebuild it in a spreadsheet

Put months January through December in A2:A13, monthly active counts in B, named seats in C and the monthly rate in H1. Enter these formulas in row 2 and fill down through row 13.

| Column | Formula | Cost |
|---|---|---|
| D | `=C2*$H$1` | Named |
| E | `=B2*$H$1` | Monthly reset |
| F | `=MAX(B$2:B2)*$H$1` | Peak to date |

Sum each cost column separately. For a monthly seat minimum, apply MAX to the billable count and the minimum before multiplying by the rate. Ask for the actual tier schedule if rates change with volume.

## Send this with the quote request

> Please show April and May invoices for this scenario. Does an invitation count before first login? Does a person who belongs to two customer accounts count twice? When can we reduce the billable quantity? List staff licences, support, integration fees and export costs separately.

Add setup and migration once. Include recurring support and staff time on both sides of a build-versus-buy comparison. For a custom build include hosting, maintenance and any third-party licences. Keep unknowns blank and flag them before making a decision.

For a [custom portal estimate from NG Labs](https://nglabs.cc/client-portal-development/?utm_source=github&utm_medium=referral&utm_campaign=labs_seat_cost_20261216), share aggregate counts, the approval steps and the systems involved. Leave customer names and records out.
