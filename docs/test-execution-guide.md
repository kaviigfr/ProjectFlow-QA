# Prioritized manual execution guide

Record a human tester, date and time with zone, verified environment, build provenance, browser and viewport, fixture namespace, and scope. Use the [environment checklist](test-environment.md) before each run and the [traceability matrix](requirements-traceability.md) for exact expected results and case steps.

| Order | Cases | Expected result and evidence |
| --- | --- | --- |
| 1 · Signed-out UI | TC-AUTH-001 | Sign-in heading, fields and action render. Capture a signed-out screenshot. |
| 2 · Authentication and roles | TC-AUTH-003, TC-ROLE-001/002, TC-SEC-001/002 | Valid sign-in opens the workspace. An invalid password is rejected. Role and tenant views stay scoped. Record browser/session aliases and sanitized observations for each role. |
| 3 · Fixture workflows | TC-AUTH-002, TC-ORG-001/002, TC-INV-001/002, TC-PRJ-001/002, TC-TASK-001/002/003 | Approved profiles, organizations, invitations, projects and tasks follow expected rules. Record fixture aliases, HTTP statuses where applicable, and boundary lengths. Never capture invitation secrets. |
| 4 · Planning | TC-SPR-001/002/003 | Observe the one-active-sprint limit, accepted estimates, and completion disposition. Record before/after sprint and task states. |
| 5 · Collaboration | TC-COL-001, TC-DM-001, TC-CHN-001, TC-NOT-001 | Observe author/participant controls, discovery rules, and persisted notification read state. Capture role-specific views. |
| 6 · Workspace and UI | TC-MYT-001, TC-ACT-001, TC-UI-001/002 | Compare expected task grouping and activity filters, then record viewports and theme persistence. Capture both viewport and theme samples. |

Execute read-only observations against the baseline before cases that change it. Reserve separate disposable records for idempotent profile provisioning, new invitation recipients, duplicate-slug checks, and mutation scenarios where the baseline roles or state would make the case invalid. Obtain approval for any additional accounts or fixture writes and record the extra fixtures. If prerequisites are unavailable when a case is scheduled, record the blocker and owner in the run record.

Use a separate browser profile for each identity. For a manual API case, have the tester submit each request and inspect the response. Automated probes stay in their own evidence record. Record actual results and a timestamp for each completed observation. Use PASS when the observation matches the expected result, FAIL for a verified mismatch, BLOCKED for an attempted case that cannot proceed, and NOT RUN for untouched cases. Link reproducible mismatches to the [defect template](../manual-testing/bug-reports/bug-report-template.md).

Keep replies, screenshots, request summaries, and evidence references sanitized. Replace user-specific identifiers with fixture aliases and remove authorization headers, tokens, cookies, invite links, and any personal data.
