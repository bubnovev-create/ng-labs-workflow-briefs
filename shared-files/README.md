# How to update a shared file in a client portal without rewriting history

A print shop moves its collection desk from Gate A to Gate B. Two clients have open orders. A third client collected last week. If all three orders point to the same editable file, the old order now tells the wrong story. If each order has its own copy, someone has to find every open order and change it.

The question for your portal brief is **when should a record stop receiving updates?**

[Download the offline demo](https://github.com/bubnovev-create/ng-labs-workflow-briefs/raw/refs/heads/main/shared-files/portal.html) and open the saved HTML file in a browser. It runs locally with fictional data. You can also [inspect the source](portal.html) or use the table below without running the demo.

## Try this before accepting a quote

Ask the supplier to use a single instruction sheet for all three orders. Save the three links before you start. After every action, return to the same links.

| Action | Open order 041 | Open order 042 | Closed order 033 |
| --- | --- | --- | --- |
| Save Gate B as a draft | A | A | A |
| Approve the draft and pause | A | A | A |
| Publish the approved file | B | B | A |
| Restore the previous release | A | A | A |
| Publish revision 02 again | B | B | A |

If one open order still shows A after publication, check whether it points at a copy or a cached response. If the closed order changes to B, check whether it points at the latest file instead of the version used at collection.

**One more test for the real portal.** Close order 041 while revision 02 is live, then restore revision 01. Now 041 should stay at B, 042 should return to A, and 033 should still show A. This catches a system that sends every archived order to the first version. The offline example keeps the three order states fixed.

## What the supplier should price

| Decision | Evidence to ask for |
| --- | --- |
| Which links follow updates? | A list of affected open records and excluded closed records before publication. |
| What freezes the file? | A revision identifier and a retrievable, unchanged copy at the agreed event. An editable cloud link alone cannot preserve a historical file. |
| Who can open it? | A permitted user can fetch their own document. Another client cannot see its title, preview or download, including through a saved link. |
| What happens if a replacement fails? | The previous release remains available. Staff can see why the change stopped and safely try again. |
| What does a rollback keep? | Both releases and a history of who restored which one, when and why. |

For instructions that change over time, following a published file often makes sense. For a signed quote, a client may need a fixed copy from the moment of acceptance, even if the order is still open. Choose the rule for each document type.

The demo illustrates publication and rollback. It has no user accounts, file storage or live integration. Verify permissions, file retention and recovery in the supplier’s environment.

## Bring one example to a scoping call

Send the document type, the places where it appears and the event that should freeze it. A fictional example is enough. Leave private documents and customer details out.

[Discuss custom client portal development with NG Labs](https://nglabs.cc/client-portal-development/?utm_source=github&utm_medium=referral&utm_campaign=nglabs_shared_files_20261222&utm_content=guide) · hello@nglabs.cc

NG Labs is a brand of North Growth Lab LLC.
