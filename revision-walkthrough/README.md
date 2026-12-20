# A portal demo has eight steps. Did you see all eight?

A print supplier presents a revised carton proof. Your team agreed to eight checks. The supplier records eight observations. One action appears twice, the most useful refusal is missing and the printer can release a superseded file.

Use these fictional records to practise catching gaps in a demonstration. The local checker reads two CSVs and reports differences. It never connects to a portal.

## Agree on the starting state

The buyer approved R1. The supplier then submitted R2. In this example, submitting a replacement pauses printing until the buyer approves R2. R1 remains available for reference. **Reset to this same state before each step.** Otherwise approving R2 can change the expected answer for the printer.

| Role | What to witness from that starting state |
|---|---|
| Reviewer | Can read R1 and R2. Cannot approve R2. |
| Buyer | Can read the R1 history. Cannot approve R1 again. Can approve R2. |
| Printer | Cannot release either file while R2 awaits approval. |

A refusal needs evidence that the operation stayed blocked, such as a recorded walkthrough showing the message and the resulting unchanged job status. A hidden button by itself leaves the outcome unanswered. Record unresolved steps separately until the supplier can demonstrate them.

## Try both records

Download this folder and run the commands with Python 3.9 or later. The [agreed matrix](agreed.csv) and [recorded steps](shown.csv) each have eight rows after the header.

```sh
python3 check.py agreed.csv shown.csv
```

The first example intentionally exits with code 1.

```text
Mismatch: printer / R1 / release expected deny, recorded allow
Missing step: buyer / R1 / approve
Repeated step: buyer / R2 / approve
```

Now compare the [fictional retest](corrected.csv). The second command runs the [automated tests](test_check.py).

```sh
python3 check.py agreed.csv corrected.csv
python3 test_check.py
```

## Use this in a buying decision

1. Agree on the policy before seeing a demo. If an earlier approved proof may still go to print, record that exception and change the expected answer.
2. Keep one plan and one observation file per starting state and run. The checker matches the role, revision and action exactly, ignoring surrounding whitespace. Use the outcome labels `allow` and `deny`.
3. Give every observed step a distinct, non-sensitive evidence reference. A recording can support several steps if each reference includes a different timestamp. Keep footage and real project information in private storage.
4. Ask the supplier to replay missing and conflicting actions. Save the retest as a new file. An extra row outside the matrix is a prompt to agree on the scope.

A matching log shows that the recorded answers cover the agreed rows. People still need to review the footage and establish whether the software enforces those rules. The checker cannot inspect evidence or verify permissions in a live system.

To try a different replacement history, use [the revision examples](../revision-approval-examples.md). To discuss how an actual review process would work, see [NG Labs client portal development](https://nglabs.cc/client-portal-development/?utm_source=github&utm_medium=referral&utm_campaign=nglabs_revision_review_20261221&utm_content=demo_log).
