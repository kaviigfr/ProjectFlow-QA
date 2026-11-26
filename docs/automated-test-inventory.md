# Automated test inventory

| Suite | Entry point | Scope | Evidence |
| --- | --- | --- | --- |
| Isolated Playwright regression | [Read-only runner](../automation/playwright/readonly.mjs) | Five synthetic browser profiles, browser assertions, authenticated frontend GET checks and disposable postcondition checks after Batch 2 | [Initial run](../reports/test-results/playwright-readonly.md), [Batch 2](../reports/test-results/accelerated-batch-2.md) |
| Disposable functional API | [One-time batch](../fixtures/disposable-batch.py) | Approved local signup, two disposable organizations, invitations, project and task validation, sprint lifecycle, comment, DM, channels and notification acknowledgement | [Batch 2](../reports/test-results/accelerated-batch-2.md) |
| Postman / Newman | [Collection](../api-testing/postman/projectflow.postman_collection.json) and [runner](../api-testing/postman/run.mjs) | Local Auth session plus 13 read-only API requests, expected HTTP and JSON assertions against the original fixtures | [Batch 2](../reports/test-results/accelerated-batch-2.md) |

Coverage labels in the [traceability matrix](requirements-traceability.md) describe automated evidence against each cataloged requirement. Full means the explicitly cataloged behavior was exercised. Partial means some roles, negative paths, UI interactions, or other variants remain untested. Human results are tracked separately. Application invitation email delivery is BLOCKED.

The write batch is single-use and leaves records in place. Use the Playwright, Newman and baseline verification commands for repeatable regression. The remaining human batch is viewport usability and keyboard navigation as Member A1 in Tenant A, pending an approved human session. [Human batch](accelerated-execution.md#human-batch)
