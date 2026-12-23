# Can two people from the same team send a proof to print?

A packaging buyer asks for “two approvals” in a client portal. Both brand reviewers sign the label. The press operator can now print it, even though nobody in Production has checked the cut line.

**Ask the supplier to show that exact handoff first.** If the file is available to print, you have found a gap before paying for a rollout.

[Download the offline scorecard](https://github.com/bubnovev-create/ng-labs-workflow-briefs/raw/refs/heads/main/team-approvals/scorecard.html) · [View all 27 combinations](decisions.csv) · [Inspect the source](scorecard.html)

Save the HTML file and open it locally. Record what two suppliers actually show and download the comparison as a CSV before closing the file. There is no account, upload or automatic saving. You can also run the exercise directly from the table below.

## Give both suppliers the same brief

For this fictional print job, **A and B can each sign for Brand. C signs for Production.** Release needs one approval from each team on the current revision. An open correction from anyone blocks release. A replacement starts with no approvals. These are example requirements to agree with the buyer.

Use a sample label and a test queue disconnected from the press. Start each row with a fresh test job. Unless specified, reviewers who have not acted are pending. For a hold, check that the operator cannot send the artwork to the queue. For a release, check the exact revision the queue receives. A green badge on the buyer’s screen is insufficient evidence.

| Test | Ask the supplier to show | Expected at the print queue |
| --- | --- | --- |
| 01 | A and B approve V1. C is pending. | Hold |
| 02 | A and C approve V1. B is pending. | Release V1 |
| 03 | B and C approve V1. A is pending. | Release V1 |
| 04 | Only C approves V1. | Hold |
| 05 | B requests a correction on V1. A and C approve V1. | Hold |
| 06 | A and C approve V1. Replace it with V2 before printing. Only A approves V2. | Hold |
| 07 | A approves V1. Replace it with V2. C acts on the old link. A approves V2. | Hold |
| 08 | Replace V1. B and C approve V2. Try the old V1 link as well. | Release V2 only |

If a test cannot be demonstrated, mark it **Not shown**. Record both a wrong revision and any unexpected release as reasons to stop and investigate. A blocked valid release needs its own fix. Passing these eight examples only covers the policy above.

## Why the first test matters

For three reviewers with three choices each, there are 27 possible states for one revision. In 19, somebody has requested a correction. Both rules below hold those jobs. Here are the eight remaining states.

| Approvals recorded | Any two people | Both teams |
| --- | --- | --- |
| None, A only, B only or C only | Hold | Hold |
| **A and B only** | **Release** | **Hold** |
| A and C only, B and C only or all three | Release | Release |

Only one state separates the two rules. A demonstration that always starts with A and C approving will miss it. The [CSV](decisions.csv) lists every combination. These counts describe possible states, not the probability of a printing error.

## Turn a failed test into a quote

Suppose the existing tool passes tests 02–08 but fails 01. Ask whether a required Production group can fix it. Have the supplier repeat 01, 02 and 03 with that setting enabled. A change that makes everyone mandatory would fix test 01 while blocking both valid pairs.

Price configuration, custom development, extra seats and the retest separately. For example, a USD 900 setup with three additional seats at USD 25 per month costs **USD 1,800 in year one**. A USD 1,500 change with USD 40 monthly maintenance costs **USD 1,980**. With the same scope and no other fees the second option becomes cheaper in month 18. Compare only options that pass the required tests. These figures are illustrative.

For an estimate, share the required teams, one failed test and the revision the operator actually saw. Leave client names and artwork out. [Scope a client portal with NG Labs](https://nglabs.cc/client-portal-development/?utm_source=github&utm_medium=referral&utm_campaign=nglabs_team_approvals_20261223#pricing) or write to **hello@nglabs.cc**.

NG Labs is a brand of North Growth Lab LLC.
