# Accelerated QA Batch 4

**Environment** Reviewed local runtime with the approved disposable namespace pfqa-202611270003. The original and prior disposable namespaces were preserved.

## Disposable coverage run

| Stage | Status | Actual observation |
| --- | --- | --- |
| B4-SETUP | PASS | One disposable organization and two accepted development invitations; exact actor roles verified. |
| B4-PRJ | PASS | Admin created and renamed the project; Member readback matched; missing name returned 400. |
| B4-TASK | PASS | Assigned non-status edit and unassigned status edit returned 403; both task records were unchanged. |
| B4-SPR-002 | PASS | All seven supported estimates and explicit unset passed, including readback. |
| B4-SPR-003 | PASS | Completion without disposition returned 400; sprint stayed ACTIVE and task stayed assigned. |
| B4-COL-NOT | PASS | Only mentioned Admin received the notification; nonauthor edit returned 403 and comment was unchanged. |
| B4-ROLE | PASS | Owner promoted Member A1 to ADMIN and restored MEMBER; both roles matched authenticated readback. |

Read-only PostgreSQL verification confirmed expected and actual counts matched: one organization, three memberships, two invitations, one project, two tasks, one sprint, one comment, one mention and two notification records. No additional Auth account was needed. Existing synthetic sessions were authorized. Both previous scoped snapshots matched before and after the write batch and after regression. Session metadata is outside the preservation snapshots.

## Regression

| Suite | PASS | FAIL | Skipped |
| --- | ---: | ---: | ---: |
| Selenium | 9 | 0 | 0 |
| REST Assured | 13 | 0 | 0 |
| JUnit 5 and Mockito QA framework | 9 | 0 | 0 |
| PostgreSQL JDBC | 8 | 0 | 0 |
| Playwright browser and GET regression | 15 | 0 | 0 |
| Newman API requests | 14 | 0 | 0 |

Java completed November 27, 2026 at 02:07:15 +05:30. The regression asserts the exact authorized membership set after adding the third workspace. It also adds logout, My Tasks search/priority/sprint filters and Activity Feed project/actor filtering. The 14 Newman requests passed 27 assertions. Raw private reports remain local.

- Java JUnit XML under `automation/java-qa/target/surefire-reports/`.
- Playwright screenshots, traces and results under `fixtures/.local/playwright/2026-11-26T20-37-53-739Z/`.
- Sanitized private Newman results under `fixtures/.local/newman/2026-11-26T20-37-52-823Z/`.

## Security and benchmark

The [defensive assessment](batch-4-security.md) records 13 passing standalone checks and the separate passing Selenium logout observation. Expired bearer verification was BLOCKED and ZAP passive scanning was NOT RUN. No confirmed product defect or vulnerability was observed in the executed scope.

The [JMeter benchmark](batch-4-performance.md) completed 165 HTTP samples with zero errors across the three bounded loads. Raw reports remain ignored. Application invitation email delivery remains BLOCKED. Human execution remains two PASS and 25 NOT RUN.
