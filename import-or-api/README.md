# CSV import or live API? Price the same 800 orders two ways

A dispatch team handles 800 orders a month. It can wait until lunch and closing time for new work, or it can send drivers out four times a day. **The number of orders stays the same. The number of times someone has to check a file doubles.** That can change which web app quote costs less in year one.

[Download the offline calculator](https://github.com/bubnovev-create/ng-labs-workflow-briefs/raw/refs/heads/main/import-or-api/compare.html) · [Read the source](compare.html)

Save the HTML file and open it locally with JavaScript enabled. Change **Runs per month** from 40 to 60 to 80. Select **Copy comparison** to take the assumptions into a supplier discussion. The calculator works without an account or network connection. The figures below are fictional USD estimates for a buying exercise.

## Count decisions, then price the work

Ask both suppliers to price the same order queue, assignment rules and exception handling. For this example a run is one dispatch window. The team checks a batch of orders before dispatch. The API transfers changes continuously, but someone still checks exceptions at each window. Do not count an API request for each order as a separate staff review.

| Assumption | CSV import | Live API |
|---|---:|---:|
| Build hours at $100/hour | 120 | 180 |
| Additional setup | $0 | $0 |
| Monthly access and support | $0 | $100 |
| Staff time per window at $50/hour | 15 minutes | 3 minutes |
| Staff cost per window | $12.50 | $2.50 |

Each extra window saves $10 of staff time with the API. The API costs $6,000 more to build and $1,200 more in annual fees. It takes 720 windows to cover that difference in the first year.

| 20 dispatch days per month | Windows per month | Orders per window on average | Year one with CSV | Year one with API |
|---|---:|---:|---:|---:|
| Twice daily | 40 | 20 | **$18,000** | $20,400 |
| Three times daily | 60 | 13.3 | $21,000 | $21,000 |
| Four times daily | 80 | 10 | $24,000 | **$21,600** |

At 40 windows the API saves $300 each month after fees. Cumulative costs tie at month 20. The API pulls ahead in month 21. At 80 windows it pulls ahead in month 9.

**Try a peak season.** Suppose you run 40 windows in nine months and 80 in the remaining three. That makes 600 windows, or 50 per month on average. At these flat rates CSV costs $19,500 for the year and the API costs $20,700. Using the peak month for the whole year would pick the wrong quote. Use the average only for the annual total. For the exact crossover month with uneven demand, add each month's actual costs in sequence.

## Test what the cheaper option misses

Give both suppliers this rehearsal with invented data. Decide how late a cancellation can arrive before a driver must be contacted directly.

| Time | Test | Evidence to ask for |
|---|---|---|
| 11:45 | Export a batch that includes order 142. | A count and the source timestamp. |
| 11:52 | Cancel 142 in the source system. | The cancellation time and the person responsible for late changes. |
| 11:55 | Make the latest update unavailable to dispatch. | The dispatcher can see how old the data is and who should reconcile it. |
| 12:00 | Attempt to release the route. | If the agreed rule requires a fresh check, hold 142 until confirmed. Show the reason and next action. |
| 12:05 | Restore the update and replay the original batch. | The cancelled order stays cancelled. There is no second job for the driver. |

If an option cannot meet the agreed cutoff, ask what it costs to fix that gap before comparing totals. For example, a second manual check might add five minutes to every file import. At 40 windows that adds about $2,000 per year. A live connection also needs a plan for outages. Include exception time once, either in minutes per window or as a separate cost.

## What to ask for in the quote

> Please price file import and live integration for the same order queue. We run ___ dispatch windows per month, including ___ in peak months. A change must appear within ___ minutes. Show us how you handle a late cancellation and an old file. Separate setup, recurring charges, staff time and the cost of recovery. Who owns the check when the latest update is missing?

Use one currency and the same tax basis throughout. The example holds rates, fees and minutes per window constant. If larger files take longer, time both sizes and enter the observed minutes for each scenario. If charges vary per order, include those in each option's monthly fees. Staff capacity freed up only reduces cash spending if the paid hours actually fall.

[Compare the scope of a custom web application and request an estimate from NG Labs](https://nglabs.cc/web-app-development/?utm_source=github&utm_medium=referral&utm_campaign=nglabs_dispatch_windows_20261225#pricing). A sample schedule and the maximum delay you can tolerate are enough for a first conversation. Leave customer records and credentials out.

NG Labs is a brand of North Growth Lab LLC.
