# Responsive UI and theme

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-UI-001 · Check workspace layout at mobile and desktop widths

| Field | Value |
| --- | --- |
| Test case ID | TC-UI-001 |
| Requirement ID | REQ-UI-001 |
| Module | Responsive UI and theme |
| Objective | Check workspace layout at mobile and desktop widths |
| Preconditions | Approved fixture session and browser viewport controls |
| Test data | 375 px and 1440 px viewport widths |
| Priority | P2 |
| Test type | Boundary / manual UI |
| Expected result | Primary content remains usable and navigation accessible at both widths without page-level horizontal overflow. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Open the workspace at 375 px.
2. Inspect navigation and primary content.
3. Repeat at 1440 px.

## TC-UI-002 · Check theme selection and persistence

| Field | Value |
| --- | --- |
| Test case ID | TC-UI-002 |
| Requirement ID | REQ-UI-002 |
| Module | Responsive UI and theme |
| Objective | Check theme selection and persistence |
| Preconditions | Approved fixture session and a browser with storage enabled |
| Test data | Light, Dark, System; dark OS emulation |
| Priority | P2 |
| Test type | Positive / manual UI |
| Expected result | Explicit choices persist and System follows the emulated preference. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Select Light and reload.
2. Select Dark and reload.
3. Select System and emulate a dark OS preference.
