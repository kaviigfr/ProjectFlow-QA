# Accelerated QA Batch 3

**Completed** 2026-11-27 01:56:34 +05:30 (Asia/Colombo).

**Environment** Reviewed isolated runtime and namespaces pfqa-202611270001 and pfqa-202611270002. JDK 25.0.2, Maven 3.10.0, Chrome for Testing and ChromeDriver 159.0.8154.6.

| Framework | PASS | FAIL or error | Skipped | JUnit XML basename |
| --- | ---: | ---: | ---: | --- |
| Selenium | 8 | 0 | 0 | `TEST-qa.SeleniumRegressionTest.xml` |
| REST Assured | 11 | 0 | 0 | `TEST-qa.ApiRegressionTest.xml` |
| JUnit 5 / Mockito framework unit tests | 9 | 0 | 0 | `TEST-qa.FrameworkUnitTest.xml` |
| PostgreSQL JDBC | 8 | 0 | 0 | `TEST-qa.DatabaseIntegrityTest.xml` |

All 36 checks passed in the final Maven run. Raw XML remains under the ignored `automation/java-qa/target/surefire-reports/` directory.

## Observations

- **Selenium** The public sign-in controls rendered. Synthetic authentication opened the workspace overview. Admin A saw Member A1 without Change role and could see the project creation affordance. Member A1 navigated the project board, narrowed My Tasks by project, and retained Light and Dark preferences across reloads. The Tenant B fixture link was denied in the Tenant A session.
- **REST Assured** The signed-out API returned 401. The local subject, approved workspace roles, scoped projects, assigned tasks, and active sprint matched. MEMBER invitation list and invitation activity filtering returned 403. Cross-tenant organization, project, task, and sprint reads returned 404. DM reads were restricted to participants, and the persisted notification read state was scoped to its recipient. Combined My Tasks project and status filters returned the expected assigned task.
- **JUnit and Mockito** Nine independent QA framework tests passed, including four tests that isolated the Auth transport with a Mockito mock. The original application unit suites were reviewed separately. [Application test review](../../docs/application-test-review.md)
- **PostgreSQL JDBC** Flyway versions 1–10 all succeeded. Combined fixtures contained 4 organizations, 12 memberships, 9 invitations, 5 projects, 16 tasks, 5 sprints, 7 conversations, 13 messages and 1 comment. Checks found no unvalidated foreign keys or scoped relationship violations. Original fixture counts and checksums matched all 14 sections of the pre-write Batch 2 snapshot. The independent post-run baseline verification matched again and confirmed the disposable counts.

## Earlier attempts and limitations

The first run's three live suites stopped during preflight with an empty HTTP response header under the Java client's default protocol negotiation. The second run passed the API, database and framework unit suites. Its eight browser errors traced to the sign-in button locator including an aria-hidden arrow. Selenium now locates the submit control and separately asserts its accessible name. Eight private failure screenshots were retained under `fixtures/.local/java-selenium/`. The final run used HTTP/1.1 and the corrected locator. Selenium emitted a browser CDP compatibility warning. The suite used standard WebDriver commands and all tests completed.

No product defects were confirmed. The run used approved local Auth sessions and read-only fixture access. No persistent fixture writes were performed. Application invitation email delivery remains BLOCKED. Human results remain two PASS and 25 NOT RUN.

The [coverage matrix](../../docs/requirements-traceability.md) identifies 12 full and 12 partial requirement mappings. Repeated checks in a new framework do not add unique requirements. See the [gap review and grouped future approval scope](../../docs/java-coverage-gaps.md).
