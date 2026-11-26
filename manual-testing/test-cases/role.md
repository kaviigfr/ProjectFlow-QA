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

## TC-ROLE-002 · Preserve the sole owner

| Field | Value |
| --- | --- |
| Test case ID | TC-ROLE-002 |
| Requirement ID | REQ-ROLE-001 |
| Module | Role-based access |
| Objective | Check protection for the final OWNER in the team UI |
| Preconditions | Approved disposable tenant with exactly one OWNER and explicit approval for the attempted change. |
| Test data | Owner A and the tenant member directory |
| Priority | P1 |
| Test type | Permission / manual browser |
| Expected result | The UI prevents the change or reports a rejection. The organization still has one OWNER. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Sign in as the sole OWNER.
2. Inspect the role-change or removal options for that owner.
3. If the page offers the action, attempt to change the role to MEMBER and reload.
