# Task collaboration

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-COL-001 · Check comment ownership controls

| Field | Value |
| --- | --- |
| Test case ID | TC-COL-001 |
| Requirement ID | REQ-COL-001 |
| Module | Task collaboration |
| Objective | Check comment ownership controls |
| Preconditions | Two approved members in one disposable project |
| Test data | Synthetic comment text and replacement text |
| Priority | P1 |
| Test type | Permission / manual UI |
| Expected result | Both can read the comment. Only the author sees edit/delete actions, and the edit persists. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Post a comment as the first member.
2. Open the task as the second member and inspect comment actions.
3. Return as the first member and edit the comment.
