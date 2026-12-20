# A holiday cover test for client portal suppliers

A printer has two jobs for the same buyer. A substitute may approve artwork for **Labels** until Monday at 09:00 UTC. **Packaging** stays with the usual approver. What happens if the substitute opens a proof at 08:59 and clicks Approve at 09:01?

Use fictional jobs and reset the demo between rows. Give both suppliers the same table. Ask them to show the decision history after each attempt.

| Attempt | Expected result | Evidence to keep |
| --- | --- | --- |
| Substitute signs Labels v3 at 08:59 | Accept once | One decision naming the substitute, original owner, version and time |
| Same open tab submits at 09:01 | Decline | Labels stays pending for its owner |
| Substitute opens Packaging during cover | Hide the proof | No thumbnail or file available to the substitute |
| Printer replaces v3 with v4 before the click | Decline v3 | v4 stays pending until reviewed |
| Owner ends cover early | Decline a later click | End time and person ending cover remain visible |
| Owner returns after a valid approval | Keep the decision | History still names the substitute |

## Compare two quotes

Ask each supplier to fill in one row per test with **included / configuration / custom work**, one-off price, recurring seat charge and who can end cover. A supplier might include a backup reviewer but charge separately for project limits or expiry.

For example, assume USD 600 setup plus USD 25 per active month versus USD 820 setup with cover included. At four billed months in year one the first quote costs USD 700. At nine it costs USD 825. Check the minimum seat term and compare only offers that meet the required tests.

Run [the local example](check_cover.py) with `python3 check_cover.py` to see the time and version rules, including the exact cutoff. It models one approval decision with synthetic inputs. Visibility and history still need a supplier demonstration.

For a [client portal development estimate](https://nglabs.cc/client-portal-development/?utm_source=github&utm_medium=referral&utm_campaign=labs_delegate_20261220), send the job type, the role covering leave and the cutoff time zone to **hello@nglabs.cc**. Leave out real client records.
