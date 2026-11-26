# Organization management

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-ORG-001 · Create and find a synthetic organization

| Field | Value |
| --- | --- |
| Test case ID | TC-ORG-001 |
| Requirement ID | REQ-ORG-001 |
| Module | Organization management |
| Objective | Create and find a synthetic organization |
| Preconditions | Approved disposable signed-in user |
| Test data | Unique synthetic organization name and slug |
| Priority | P1 |
| Test type | Positive / manual UI |
| Expected result | The organization appears and the creator is identified as OWNER. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Create the organization from the workspace.
2. Return to the organization list and reopen the organization.

## TC-ORG-002 · Check a duplicate organization slug

| Field | Value |
| --- | --- |
| Test case ID | TC-ORG-002 |
| Requirement ID | REQ-ORG-002 |
| Module | Organization management |
| Objective | Check a duplicate organization slug |
| Preconditions | Approved fixture organization and a user allowed to create an organization |
| Test data | Existing fixture slug and different synthetic name |
| Priority | P2 |
| Test type | Validation / manual API |
| Expected result | The API returns 409 SLUG_ALREADY_EXISTS and no second organization is listed. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Submit an organization create request using the fixture slug.
2. Refresh the organization list.
