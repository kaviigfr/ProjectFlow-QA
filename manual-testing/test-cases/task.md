# Task management

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-TASK-001 · Create and assign a task

| Field | Value |
| --- | --- |
| Test case ID | TC-TASK-001 |
| Requirement ID | REQ-TASK-001 |
| Module | Task management |
| Objective | Create and assign a task |
| Preconditions | Approved manager and MEMBER in a disposable project |
| Test data | Synthetic task title and fixture member |
| Priority | P1 |
| Test type | Positive / manual UI |
| Expected result | Initial status is Backlog and priority is Medium. The saved assignee is shown after refresh. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Create a task with only a title using the available defaults.
2. Open its details.
3. Assign the fixture member and reload.

## TC-TASK-002 · Check assigned MEMBER edit controls

| Field | Value |
| --- | --- |
| Test case ID | TC-TASK-002 |
| Requirement ID | REQ-TASK-002 |
| Module | Task management |
| Objective | Check assigned MEMBER edit controls |
| Preconditions | Approved MEMBER assigned to a disposable task |
| Test data | Fixture task and In Review status |
| Priority | P1 |
| Test type | Permission / manual UI |
| Expected result | Status change persists. Manager-only edits are unavailable. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Open the assigned task as MEMBER.
2. Inspect edit capabilities.
3. Move the task to In Review and reload.
