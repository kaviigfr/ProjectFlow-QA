# Batch 6 final release verification

The Batch 5 checkpoint is `089f566eaeb50500e84777a0462f9a5727354194`. Actionlint 1.7.12 validated the database-free and gated integration workflows. Local equivalent commands passed for repository checks, redacted secret scanning, Playwright and Postman static validation, Java framework tests, and unit-only and local consolidated report generation. GitHub-hosted execution remains unverified.

| Suite | Result | Evidence timing |
| --- | --- | --- |
| JUnit and Mockito | 9 PASS, 0 FAIL | Rerun in Batch 6 |
| REST Assured | 18 PASS, 0 FAIL | Rerun in Batch 6 |
| Selenium | 9 PASS | Selected archived Batch 4 evidence |
| PostgreSQL JDBC | 8 PASS | Selected archived Batch 4 evidence |
| Playwright | 15 PASS | Selected archived Batch 4 evidence |
| Newman | 14 PASS | Selected archived Batch 4 evidence |
| Standalone security | 13 PASS, 1 BLOCKED and 1 NOT RUN | Selected archived Batch 4 evidence, with ZAP completed separately in Batch 5 |
| JMeter | 165 samples, no errors | Selected archived Batch 4 evidence |

REST Assured completed November 27, 2026 at 14:35:47 +05:30. A legitimate completed-sprint event resolved to the approved project and actor. Project analytics overview returned the expected four tasks to the authorized member and HTTP 404 to the other tenant. Read-only comparisons confirmed both previous fixture snapshots and the expected current disposable counts. No fixture records were changed. No product defect was confirmed.

Requirement coverage remains 19 full and five partial. Human execution remains 2 PASS and 25 NOT RUN. Application invitation email delivery and genuine expired-token testing remain BLOCKED. [Exact gaps](../../docs/release-coverage.md) · [Human checklist](../../docs/test-execution-guide.md#remaining-human-usability-batch) · [Consolidated results](../consolidated/summary.md)

The publication audit found non-noreply author and committer addresses in all 11 reachable commits, including all nine on main. There are no tracked raw screenshots or traces. The exact GitHub-issued noreply identity, permission for project-specific material, and license choice remain approval decisions. [Release audit](../../docs/public-release-audit.md) · [Publication procedure](../../docs/publication-procedure.md)
