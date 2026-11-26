# Project management

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-PRJ-001 · Create and edit a project

| Field | Value |
| --- | --- |
| Test case ID | TC-PRJ-001 |
| Requirement ID | REQ-PRJ-001 |
| Module | Project management |
| Objective | Create and edit a project |
| Preconditions | Approved OWNER and MEMBER in one disposable tenant |
| Test data | Two synthetic project names |
| Priority | P1 |
| Test type | Positive / manual UI |
| Expected result | The updated name appears to the MEMBER. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Create a project as OWNER.
2. Rename it as OWNER.
3. Open the project list as MEMBER.

## TC-PRJ-002 · Compare project name lengths of 150 and 151

| Field | Value |
| --- | --- |
| Test case ID | TC-PRJ-002 |
| Requirement ID | REQ-PRJ-002 |
| Module | Project management |
| Objective | Compare project name lengths of 150 and 151 |
| Preconditions | Approved project manager in a disposable tenant |
| Test data | Two nonblank ASCII names of exactly 150 and 151 characters |
| Priority | P2 |
| Test type | Boundary / manual API |
| Expected result | The first request creates a project and the second returns 400 INVALID_INPUT. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Submit the 150-character project name.
2. Submit the 151-character project name.
3. Inspect the project list.
