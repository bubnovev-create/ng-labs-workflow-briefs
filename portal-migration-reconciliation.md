# A two-job handover test for a client portal migration

A supplier reports that both jobs arrived, with all three files. Can the service desk release the right artwork for a reprint? Can the supplier find its outstanding correction? Use this exercise when comparing a full migration with a proposal that keeps closed jobs in a read-only archive. Either proposal should answer both questions.

[Download the fictional sample as JSON](portal-migration-sample.json). Open it as plain text. `source` contains the agreed starting records. `supplier_handoff` is a sample delivery with two planted discrepancies. The `files` list supplies the content for each file ID; the short label text stands in for a real attachment. No customer data or account is required.

## Give the supplier two requests

1. **“Please reprint job JOB-041.”** Start with the old job number. Find the decision, the person who approved it and the file attached to that decision. Read the colour and pack size from the file. A later draft exists, so the latest filename alone cannot answer the request.
2. **“Who owes us the correction on JOB-057?”** Find the open job by its old number, identify the correction and show whose queue it should be in. Check the destination against the source even if the total number of open jobs matches.

## Score the sample

| Old job | Evidence in the source | What the sample delivery shows | Acceptance |
| --- | --- | --- | --- |
| JOB-041 | Buyer A approved revision 3, file F-4103. Its label is blue, six units per case. | The archive says revision 3 was approved but opens F-4104. That file is the black, eight-unit draft for revision 4. | Hold the reprint. Reconnect the decision to F-4103 and open it again from the old job number. |
| JOB-057 | Buyer B requested changes to revision 2. Supplier B owns the next action, “submit corrected proof.” | The portal shows the correction and the right file. The next owner is empty. | Hold workflow sign-off. Restore the agreed owner and verify that Supplier B can find the job in its work queue. |

For each supplier, record **old job ID · destination · expected file or owner · observed file or owner · discrepancy owner · retest result**. Mark “not demonstrated” wherever the bidder supplied only a record count. In this sample two jobs are present and neither passes its complete task. Once the two mapping errors are corrected, both sample tasks can be reviewed again. Reconcile the full inventory separately before accepting an actual migration.

When requesting a price, name who fixes these exceptions and whether archive access, retrieval and retesting are included. Use those answers in the [NG Labs client portal quote comparison](https://nglabs.cc/client-portal-development/?utm_source=github&utm_medium=referral&utm_campaign=nglabs_portal_migration&utm_content=two_job_handoff_20261210#quote-comparison).
