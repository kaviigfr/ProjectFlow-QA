# Public and private channels

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-CHN-001 · Compare public and private channel discovery

| Field | Value |
| --- | --- |
| Test case ID | TC-CHN-001 |
| Requirement ID | REQ-CHN-001 |
| Module | Public and private channels |
| Objective | Compare public and private channel discovery |
| Preconditions | Approved member, public fixture channel, and private fixture channel with that member excluded |
| Test data | Two distinguishable synthetic channel names |
| Priority | P1 |
| Test type | Positive and permission / manual UI |
| Expected result | The public channel is discoverable and appears after joining. The private channel is absent. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Open the channel browser as the member.
2. Find and join the public fixture channel.
3. Inspect channel navigation for the private fixture channel.
