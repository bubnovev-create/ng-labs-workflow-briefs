# How to scope order exceptions in a B2B customer portal

A distributor can automate clean reorders while still spending the day answering emails about short stock, changed prices and uncertain shipments. Before asking for a portal quote, choose what a buyer can decide in the portal, who owns the exception internally and what evidence closes it.

## Worked example: one short-stock decision

This is an illustrative acceptance exercise with fictional records. It describes a proposed workflow.

A wholesale buyer submits reorder **PO-2149** for 24 units at an agreed price of **$18 each**. The supplier can promise 16 units for Tuesday. Another eight may be available on Friday. The purchase order says **ship together**, and the buyer’s purchasing manager can approve exceptions to that instruction.

1. Operations proposes 16 units on Tuesday and eight on Friday. The buyer sees which date is confirmed, which is estimated and who will confirm the second date. The screen keeps the original request and the proposed revision visible.
2. The purchasing manager accepts the split for that revision. Save the order reference, revision, decision, actor, time and revised quantities. The buyer's original request remains readable. A sales viewer can see the decision and cannot accept it.
3. If a later revision changes either quantity, date, unit price or freight, show the change and obtain a fresh decision before releasing affected lines. If the downstream order tool has not acknowledged the accepted revision, operations owns the unresolved handoff and the buyer sees its current status.

In the sample, 16 × $18 is $288 and eight × $18 is $144. Show $432 as the goods subtotal. State whether the split creates a second freight charge. An unknown charge stays visible for review before acceptance.

## Ask each supplier to price the same three rows

| Quote line | What to include | Evidence to review at acceptance |
| --- | --- | --- |
| Buyer decision | Original request, revised quantities and dates, confirmed versus estimated shipments, identified buyer approver | A manager approves revision 2. Opening revision 1 still shows its history. A sales viewer cannot approve either revision. |
| Operational handoff | Owner for unresolved orders, downstream order reference, acknowledgement state, safe repeat handling | Submit the same acceptance twice in a test environment. The decision remains one record. Downstream order evidence shows one accepted handoff or a visible unresolved item. |
| Change after approval | Which changes invalidate consent, how the manager sees the difference, how a held line is released | Change Friday's estimated quantity from eight to six. The remaining two units are visible. The updated terms require a new decision before that revision can be released. |

For a small pilot, run the clean reorder, the short-stock revision and the post-approval change with synthetic records. Have a buyer and an operations lead each show what they see immediately before and after every decision. Agree which cases stay manual, what the supplier will support after launch and which system is the source for the confirmed order.

## Copy into your brief

```text
Exception and trigger:
Original buyer instruction:
Proposed change and revision:
Which terms are confirmed, estimated or unknown:
Who can propose, accept and release:
Changes that require a new decision:
Authoritative system and acknowledgement:
Owner and next step while acknowledgement is missing:
Evidence to retain and acceptance reviewer:
Initial build quote and ongoing support quote:
```

To discuss the scope for your own workflow, bring one anonymised order and one awkward exception. [NG Labs client portal development](https://nglabs.cc/client-portal-development/?utm_source=github&utm_medium=referral&utm_campaign=nglabs_order_exception_brief_20261213).

NG Labs is a brand of North Growth Lab LLC.
