# Authentication and profiles

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-AUTH-001 · Inspect the public sign-in page

| Field | Value |
| --- | --- |
| Test case ID | TC-AUTH-001 |
| Requirement ID | REQ-AUTH-001 |
| Module | Authentication and profiles |
| Objective | Inspect the public sign-in page |
| Preconditions | Fresh browser with no session |
| Test data | Isolated /login URL |
| Priority | P1 |
| Test type | Positive / manual browser |
| Expected result | The ProjectFlow sign-in page displays email and password fields and a sign-in action. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Open /login without entering credentials.
2. Inspect the heading and sign-in controls.

## TC-AUTH-002 · Verify idempotent profile provisioning

| Field | Value |
| --- | --- |
| Test case ID | TC-AUTH-002 |
| Requirement ID | REQ-AUTH-002 |
| Module | Authentication and profiles |
| Objective | Verify idempotent profile provisioning |
| Preconditions | Approved disposable identity with no application profile |
| Test data | Two distinct synthetic full names |
| Priority | P1 |
| Test type | Positive / manual API |
| Expected result | The original profile is returned and the stored name remains the first name. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Provision the profile using the first name.
2. Repeat provisioning using the second name.
3. Read the profile using the same identity.

## TC-AUTH-003 · Reject an incorrect password and allow valid sign-in

| Field | Value |
| --- | --- |
| Test case ID | TC-AUTH-003 |
| Requirement ID | REQ-AUTH-001 |
| Module | Authentication and profiles |
| Objective | Check both outcomes using the same approved local account |
| Preconditions | Confirmed fixture account and signed-out browser. Explicit approval for sign-in and session creation. |
| Test data | Owner A alias, one incorrect password, and the approved password held privately |
| Priority | P1 |
| Test type | Positive and negative / manual browser |
| Expected result | The incorrect password produces an error and leaves the session signed out. The valid password opens the authenticated workspace. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Open the isolated sign-in page.
2. Submit the fixture address with one incorrect password.
3. Check the rendered error and current location.
4. Submit the approved password.
