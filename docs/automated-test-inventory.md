# Automated test inventory

| Suite | Entry point | Scope | Evidence |
| --- | --- | --- | --- |
| Isolated Playwright regression | [Read-only runner](../automation/playwright/readonly.mjs) | Five synthetic browser profiles, browser assertions, authenticated frontend GET checks and disposable postcondition checks after Batch 2 | [Initial run](../reports/test-results/playwright-readonly.md), [Batch 2](../reports/test-results/accelerated-batch-2.md) |
| Disposable functional API | [One-time batch](../fixtures/disposable-batch.py) | Approved local signup, two disposable organizations, invitations, project and task validation, sprint lifecycle, comment, DM, channels and notification acknowledgement | [Batch 2](../reports/test-results/accelerated-batch-2.md) |
| Postman / Newman | [Collection](../api-testing/postman/projectflow.postman_collection.json) and [runner](../api-testing/postman/run.mjs) | Local Auth session plus 13 read-only API requests, expected HTTP and JSON assertions against the original fixtures | [Batch 2](../reports/test-results/accelerated-batch-2.md) |

Coverage labels in the [traceability matrix](requirements-traceability.md) describe automated evidence against each cataloged requirement. Full means the explicitly cataloged behavior was exercised. Partial means some roles, negative paths, UI interactions, or other variants remain untested. Human results are tracked separately. Application invitation email delivery is BLOCKED.

The write batch is single-use and leaves records in place. Use the Playwright, Newman and baseline verification commands for repeatable regression. The remaining human batch is viewport usability and keyboard navigation as Member A1 in Tenant A, pending an approved human session. [Human batch](accelerated-execution.md#human-batch)

## Batch 3 Java suites

| Framework | Entry point | Evidence |
| --- | --- | --- |
| Selenium | [SeleniumRegressionTest](../automation/java-qa/src/test/java/qa/SeleniumRegressionTest.java) | Browser sign-in, Admin controls, projects, My Tasks, appearance and fixture workspace isolation |
| REST Assured | [ApiRegressionTest](../automation/java-qa/src/test/java/qa/ApiRegressionTest.java) | GET checks for auth, role, project/task/sprint, activity, notification and chat boundaries |
| JUnit 5 and Mockito | [FrameworkUnitTest](../automation/java-qa/src/test/java/qa/FrameworkUnitTest.java) | Independent QA configuration, Auth transport, response and fixture utilities |
| PostgreSQL JDBC | [DatabaseIntegrityTest](../automation/java-qa/src/test/java/qa/DatabaseIntegrityTest.java) | Read-only migration history, counts, joins, integrity and snapshot preservation |

See the [Batch 3 results](../reports/test-results/accelerated-batch-3.md), [coverage gap review](java-coverage-gaps.md), and [original application test review](application-test-review.md).

## Batch 4

| Suite | Entry point | Coverage |
| --- | --- | --- |
| Single-use coverage mutations | [Coverage batch](../fixtures/coverage-batch.py) | Admin project writes, task denial, sprint validation, nonauthor edit, mention and Owner role transitions |
| Defensive controls | [Security suite](../security-testing/README.md) | Known isolated GET and OPTIONS checks; browser logout in Java; ZAP passive procedure |
| Bounded local benchmarking | [JMeter plan and wrapper](../performance-testing/jmeter/README.md) | Six GET endpoints in 1-, 3-, and 5-user stages |

[Batch 4 run evidence](../reports/test-results/accelerated-batch-4.md) · [Security assessment](../reports/test-results/batch-4-security.md) · [Performance report](../reports/test-results/batch-4-performance.md)

## Batch 5

- [Repository and history scanner](../scripts/repo-checks.py) and [database-free workflow](../.github/workflows/ci.yml) validate without app credentials.
- [Consolidator](../scripts/consolidate.py) renders selected local artifacts and CI unit counters into sanitized HTML and Markdown.
- The [REST Assured suite](../automation/java-qa/src/test/java/qa/ApiRegressionTest.java) added three scoped read-only cases, bringing its current count to 16 PASS.
- [Offline ZAP](../security-testing/zap/README.md) passively reviewed five captured anonymous responses with container networking disabled. [Batch 5 evidence](../reports/test-results/accelerated-batch-5.md)

## Official beta contract

The [display-name adapter tests](../automation/contract/profile-update.test.mjs) run against explicitly selected ProjectFlow source with injected session and fetch dependencies. See [the beta report](official-beta-compatibility.md) for the command and targeted upstream suites.
