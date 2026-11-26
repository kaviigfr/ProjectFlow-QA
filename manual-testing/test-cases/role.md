# Role-based access

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-ROLE-001 · Check member administration as ADMIN

| Field | Value |
| --- | --- |
| Test case ID | TC-ROLE-001 |
| Requirement ID | REQ-ROLE-001 |
| Module | Role-based access |
| Objective | Check member administration as ADMIN |
| Preconditions | Approved ADMIN in a fixture tenant with an existing MEMBER |
| Test data | Fixture team member |
| Priority | P1 |
| Test type | Permission / manual UI |
| Expected result | The directory is visible and the role-change control is unavailable to the ADMIN. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Open the team directory as ADMIN.
2. Inspect available actions for the existing MEMBER.
