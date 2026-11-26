# Sprint planning

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-SPR-001 · Check the one-active-sprint rule

| Field | Value |
| --- | --- |
| Test case ID | TC-SPR-001 |
| Requirement ID | REQ-SPR-001 |
| Module | Sprint planning |
| Objective | Check the one-active-sprint rule |
| Preconditions | Approved manager and two planned sprints in one disposable project |
| Test data | Two fixture sprints |
| Priority | P1 |
| Test type | Negative / manual UI |
| Expected result | The first sprint is active and the second remains planned. The UI prevents or reports the second start. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Start the first sprint.
2. Attempt to start the second using the normal Sprint UI if offered.
3. Refresh the sprint list.

## TC-SPR-002 · Check allowed and unsupported estimates

| Field | Value |
| --- | --- |
| Test case ID | TC-SPR-002 |
| Requirement ID | REQ-SPR-002 |
| Module | Sprint planning |
| Objective | Check allowed and unsupported estimates |
| Preconditions | Approved manager and a disposable task |
| Test data | 21 and 22 story points |
| Priority | P2 |
| Test type | Validation / manual API |
| Expected result | 21 is accepted, 22 is rejected, and the persisted estimate remains 21. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Set the estimate to 21 using the task planning operation.
2. Submit 22 for the same task.
3. Read the task.

## TC-SPR-003 · Complete a sprint with unfinished work

| Field | Value |
| --- | --- |
| Test case ID | TC-SPR-003 |
| Requirement ID | REQ-SPR-003 |
| Module | Sprint planning |
| Objective | Verify the completion decision and preservation of unfinished tasks |
| Preconditions | Approved manager and a disposable active sprint with one DONE task and one unfinished task. Explicit approval for sprint completion. |
| Test data | Active sprint, DONE task, and IN_PROGRESS task with a known assignee |
| Priority | P1 |
| Test type | Lifecycle / manual browser |
| Expected result | The sprint is completed and the DONE task stays with it. The unfinished task moves to backlog with its status and assignee preserved. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Open the active sprint.
2. Start completion and inspect the unfinished-work prompt.
3. Choose backlog and confirm.
4. Inspect sprint history and the backlog.
