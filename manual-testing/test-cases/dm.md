# Direct messaging

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-DM-001 · Send a DM and check participant visibility

| Field | Value |
| --- | --- |
| Test case ID | TC-DM-001 |
| Requirement ID | REQ-DM-001 |
| Module | Direct messaging |
| Objective | Send a DM and check participant visibility |
| Preconditions | Two approved participants and a separate ADMIN in a disposable tenant |
| Test data | Synthetic plain-text message |
| Priority | P1 |
| Test type | Positive and permission / manual UI |
| Expected result | Participants see the message. The nonparticipant ADMIN's conversation list omits that direct conversation. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Open a direct conversation and send the fixture message.
2. Open it as the recipient.
3. Inspect the ADMIN's own conversation list.
