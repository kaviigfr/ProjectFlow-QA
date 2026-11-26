# Notifications

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-NOT-001 · Read a task-assignment notification

| Field | Value |
| --- | --- |
| Test case ID | TC-NOT-001 |
| Requirement ID | REQ-NOT-001 |
| Module | Notifications |
| Objective | Read a task-assignment notification |
| Preconditions | Approved manager and distinct recipient in one disposable tenant |
| Test data | New task assigned to the recipient |
| Priority | P1 |
| Test type | Positive / manual UI |
| Expected result | The assignment entry is visible to the recipient. Its read state persists and the unread count decreases by one when no other notifications arrive. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Assign the task as manager.
2. Open notifications as recipient and note unread state.
3. Mark the notification read and refresh.
