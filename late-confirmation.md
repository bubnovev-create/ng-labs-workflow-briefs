# One print job or two? A late confirmation drill

**A 10-minute integration recovery exercise for a buyer and a supplier.** Ask the supplier to show the print queue as well as the customer portal. Both can say “complete” when a second batch of cartons is already running.

This fictional exercise assumes one approved print job per order revision. It uses invented references. Run it in a demonstration with simulated events, away from production. No real printer, customer data or service account is needed.

## Give the operator just this card

Order C-44, revision 3, calls for 150 cartons. The printer accepted the request at 09:00. The portal timed out. A customer calls at 09:04. What can you tell them, and which record would you look for before deciding whether to resend?

| Local time | Reveal one row at a time | Ask the operator |
|---|---|---|
| 09:04 | The portal says pending. A scheduled retry is waiting. | Can you hold this item while unrelated orders continue? |
| 09:05 | The supplier sees one queued job, J-7, for C-44 r3 × 150. | Which reference will you attach to the approval? |
| 09:06 | A late acknowledgement confirms J-7. | What changes in the portal? Does any work start twice? |
| 09:07 | An older “queued” message arrives for J-7. | Can it undo a confirmed transfer? |
| 09:08 | A second confirmation arrives. Reveal its job ID only after the operator asks. | Which of the two endings below applies? |

<details>
<summary>Open the two endings and the answer key</summary>

* **J-7 again.** Keep one confirmed transfer. A repeated notification is harmless only if the receiver still has a single matching job. Confirming a transfer does not prove the cartons shipped.
* **J-8.** Two different jobs exist for the same revision. Pause release where possible, record both IDs and ask the production owner what has already run. Keep the exception open until the disposition of each job is documented. The customer should not have to approve the order again.

The opening answer can be as short as “We have your approval. I’m checking the printer’s queue before anyone sends another order.” At 09:05, reconcile the matching job and hold the scheduled resend. A conflicting revision or quantity calls for review before further action.

</details>

## Try the event order offline

Save the following block as `check.py` and run `python3 check.py`. It checks 24 ways to deliver four indexed messages for each ending, including an initial receipt notice. The receiver’s job ID identifies a physical job in this example. A real integration needs its own contract for identity, split jobs and downstream evidence.

```python
from itertools import permutations

APPROVAL = ("C-44", 3, 150)
queued = ("J-7", "C-44", 3, 150, "queued")
confirmed = ("J-7", "C-44", 3, 150, "accepted")
late_copy = ("J-7", "C-44", 3, 150, "accepted")
second_job = ("J-8", "C-44", 3, 150, "accepted")


def evaluate(events):
    jobs = set()
    accepted = False
    conflict = False
    for job, order, revision, units, state in events:
        if order != APPROVAL[0]:
            continue
        if not job or (order, revision, units) != APPROVAL:
            conflict = True
        jobs.add(job)
        accepted |= state == "accepted"
    if conflict or len(jobs) > 1:
        return "review", len(jobs)
    if accepted:
        return "transfer confirmed", 1
    return "hold", len(jobs)


def expect(events, result):
    actual = evaluate(events)
    if actual != result:
        raise AssertionError((events, actual, result))


# An empty or delayed report never authorizes a resend.
expect([], ("hold", 0))
expect([queued], ("hold", 1))
expect([confirmed, ("J-2", "C-45", 3, 150, "accepted")],
       ("transfer confirmed", 1))
expect([confirmed, ("J-7", "C-44", 2, 150, "accepted")], ("review", 1))
expect([confirmed, ("J-7", "C-44", 3, 151, "accepted")], ("review", 1))
expect([("", "C-44", 3, 150, "accepted")], ("review", 1))

for last, expected in [(late_copy, ("transfer confirmed", 1)),
                       (second_job, ("review", 2))]:
    records = [queued, confirmed, ("J-7", "C-44", 3, 150, "received"), last]
    count = 0
    for sequence in permutations(range(len(records))):
        expect([records[i] for i in sequence], expected)
        count += 1
    print(count, "delivery orders:", expected)
```

Expected output for the two endings:

```text
24 delivery orders: ('transfer confirmed', 1)
24 delivery orders: ('review', 2)
```

The checker classifies the supplied observations. It cannot prove the supplier has reported every job. Compare the receiver’s current queue with the portal and document what actually ran before closing an incident.

## Put this in the acceptance record

| Order and revision | Job IDs verified at receiver | Unwanted side effect | Who decides next | Evidence needed to close |
|---|---|---|---|---|
| C-44 r3 | J-7 and J-8 | Potential extra 150 cartons | Print supervisor | Which job ran, what was stopped and how any extra stock was handled |

For the next exercise, reconcile a whole batch with the [five-order test and recovery checklist](https://nglabs.cc/insights/integration-failure-checklist/?utm_source=github&utm_medium=referral&utm_campaign=labs_late_ack_20261229#batch-check). A missing order and an extra job can cancel each other out in the totals.

Published by NG Labs, a brand of North Growth Lab LLC.
