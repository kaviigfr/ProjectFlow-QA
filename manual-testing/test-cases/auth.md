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
| Actual result | The tester reported that the Welcome back heading, Email address field, Password field, and Sign in button were visible. Both fields remained blank. No visible errors or missing required controls were observed. |
| Execution status | PASS |
| Environment | Isolated Phase 4C staged runtime, `http://localhost:53000/login`, signed out |
| Execution date and time | Exact tester execution time unconfirmed. Recorded 2026-11-27 01:14:18 +05:30. |
| Browser and version | Unconfirmed |
| Evidence reference | `reports/screenshots/TC-AUTH-001.png` (local, ignored, verified PNG). File modified 2026-11-27 01:08:43 +05:30. |
| Defect ID | None reported |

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
| Actual result | The tester reported that the incorrect password was rejected with “Unable to sign in. Check your email and password and try again.” The sign-in page remained visible and both fields cleared. The correct password opened Tenant A, showing authenticated status, OWNER, two projects, four members, one accessible workspace, and no visible errors. |
| Execution status | PASS (negative and positive scenarios) |
| Environment | Isolated Phase 4C staged runtime, frontend `http://localhost:53000/login`, account alias `owner-a`, Tenant A |
| Execution date and time | Exact tester execution time unconfirmed. Recorded 2026-11-27 01:25:23 +05:30. |
| Browser and version | Unconfirmed |
| Evidence reference | Verified local, Git-ignored PNGs `reports/screenshots/TC-AUTH-003-negative.png` and `reports/screenshots/TC-AUTH-003-positive.png`. File modification times 2026-11-27 01:20:42 and 01:24:51 +05:30, respectively. |
| Defect ID | None reported |

### Execution steps

1. Open the isolated sign-in page.
2. Submit the fixture address with one incorrect password.
3. Check the rendered error and current location.
4. Submit the approved password.
