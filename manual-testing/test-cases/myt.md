# Cross-project My Tasks

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-MYT-001 · Verify project grouping and assignee scope

| Field | Value |
| --- | --- |
| Test case ID | TC-MYT-001 |
| Requirement ID | REQ-MYT-001 |
| Module | Cross-project My Tasks |
| Objective | Verify project grouping and assignee scope |
| Preconditions | Approved MEMBER with assigned tasks in two projects and another user's task in one project |
| Test data | Three fixture task titles and a project filter |
| Priority | P1 |
| Test type | Positive / manual UI |
| Expected result | The two assigned tasks appear under their projects. The other user's task is absent. The filter returns only the first project's assigned item. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Open My Tasks in the fixture organization.
2. Inspect both project groups.
3. Apply the first project's filter.
