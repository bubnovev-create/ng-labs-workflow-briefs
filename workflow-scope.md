# One-workflow scope

## Useful completion
A [role] needs to [complete a task] using [record], so that [observable result].

## First useful release
- Person who makes the scope decision:
- People who perform the work:
- Starting event:
- Source record and current version:
- Allowed states and transitions:
- Required information before the next action:
- Observable evidence of completion:
- Existing tool that remains authoritative:
- Explicitly manual steps:
- Deferred work and why:

## Review examples
| Situation | Expected visible state | Permitted next action | Responsible role | Evidence |
|---|---|---|---|---|
| Intended successful journey | | | | |
| Missing information | | | | |
| Repeated action | | | | |
| Changed version | | | | |
| Access removed | | | | |

## Ask two web app developers to price the same approval

A sales rep changes a quote while a manager has an earlier copy open. Which version can the manager release? Use the fictional [Q-17 sales quoting example](https://nglabs.cc/web-app-development/?utm_source=github&utm_medium=referral&utm_campaign=labs_scope_revision_20261230#sales-quoting-tool) as the price list, then try the following variation in a demo.

| Step | Record the reviewer sees | What to demonstrate |
|---|---|---|
| 1 | Revision 2, 12 units at $250 with a 12% discount, $2,640 | Leave the manager's review open without approving. |
| 2 | The rep saves revision 3 for 10 units at the same price and discount, $2,200 | Keep revision 2 available for comparison. Mark revision 3 as waiting for approval. |
| 3 | The manager clicks Approve on the old screen | Show which revision changed. Neither a stale approval nor the lower total should release revision 3. |
| 4 | The manager reviews the quantity change and approves revision 3 | Show the manager, decision time and revision on the record. Match the PDF to the approved amount. |

The discount percentage sets the approval rule in this example. A lower total can still need approval.

Ask for separate estimates for detecting a stale decision and for displaying a side-by-side comparison. The first release could show the current version and require a fresh review. A visual comparison can wait if the reviewer has another agreed way to check the change.

## Acceptance
- [ ] A named reviewer can demonstrate the useful completion.
- [ ] A refused action is demonstrated as well as an allowed action.
- [ ] Unresolved work has an owner and visible next step.
- [ ] Manual and deferred work are explicit.

Planning template from NG Labs, a brand of North Growth Lab LLC. Do not include credentials or customer records.
