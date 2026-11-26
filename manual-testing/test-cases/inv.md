# Member invitations

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-INV-001 · Accept a MEMBER invitation

| Field | Value |
| --- | --- |
| Test case ID | TC-INV-001 |
| Requirement ID | REQ-INV-001 |
| Module | Member invitations |
| Objective | Accept a MEMBER invitation |
| Preconditions | Disposable OWNER and eligible recipient. Approved local delivery sink is configured. |
| Test data | Synthetic recipient address and MEMBER role |
| Priority | P1 |
| Test type | Positive / manual UI |
| Expected result | The recipient gains MEMBER access to the target organization. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Send a MEMBER invitation.
2. Open the locally captured link as the matching recipient.
3. Open the organization and inspect membership.

## TC-INV-002 · Check a duplicate pending invitation

| Field | Value |
| --- | --- |
| Test case ID | TC-INV-002 |
| Requirement ID | REQ-INV-002 |
| Module | Member invitations |
| Objective | Check a duplicate pending invitation |
| Preconditions | Approved OWNER and a pending MEMBER invitation in a disposable tenant. Local delivery sink is configured. |
| Test data | Same synthetic recipient and role |
| Priority | P1 |
| Test type | Negative / manual API |
| Expected result | The API returns 409 INVITATION_PENDING and the address still has one pending invitation. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Submit the same invitation again.
2. Inspect the tenant invitation list.
