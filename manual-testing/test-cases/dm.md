# Direct messaging

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-DM-001 · Send a DM and check participant visibility

| Field | Value |
| --- | --- |
| Test case ID | TC-DM-001 |
| Requirement ID | REQ-DM-001 |
| Module | Direct messaging |
| Objective | Send a DM and check participant visibility |
| Preconditions | Owner A and Member A1 share the approved target DM. Admin A belongs to the separate DM with Member A2. |
| Test data | A separately approved plain-text test message, distinct from the twelve baseline fixture messages |
| Priority | P1 |
| Test type | Positive and permission / manual UI |
| Expected result | Participants see the message. The nonparticipant ADMIN's conversation list omits that direct conversation. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. As Owner A, open the existing DM with Member A1 and send the approved test message.
2. Open the same DM as Member A1 and verify the message.
3. As Admin A, inspect the conversation list and confirm the target DM is absent. The separate DM with Member A2 may be present.
