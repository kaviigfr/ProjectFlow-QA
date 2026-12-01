# ProjectFlow QA

![Java target 21](https://img.shields.io/badge/Java-target%2021-8d493a)
![Playwright](https://img.shields.io/badge/Browser-Playwright%20%2B%20Selenium-287c63)

Independent QA engineering portfolio for ProjectFlow, an organization-scoped project and task workspace. The repository contains test designs, automation, controlled synthetic fixtures and sanitized run evidence. The application and its deployment are managed separately.

## System under test

| Component | Isolated endpoint | QA focus |
| --- | --- | --- |
| Next.js frontend | `http://localhost:53000` | Browser workflows, permissions, responsive behavior |
| Spring Boot API | `http://127.0.0.1:58080` | Contracts, validation, authorization and tenant scope |
| Local Auth and Mailpit | Ports `58000` and `58025` | Synthetic sessions and local account confirmation |
| PostgreSQL | Loopback port `56432` | Migration history, data integrity and fixture preservation |

Official target: [ProjectFlow v1.0.0-beta.1](https://github.com/kaviigfr/ProjectFlow/releases/tag/v1.0.0-beta.1), commit `f677d948eb169794e6c91accf5d11a3b7dbbe0fb` (AGPL-3.0-only). See the [beta compatibility and verification report](docs/official-beta-compatibility.md).

The historical [staged runtime baseline](docs/qa-runtime-baseline.md) records inspected source differences and artifact fingerprints. Exact equivalence to a Git build is unverified.

## QA objectives and strategy

Prioritize critical account, role and tenant boundaries. Trace each requirement to reproducible cases. Use deterministic fixture aliases and separate mutation namespaces. Compare baseline fingerprints after approved writes. Use manual review for usability and keyboard behavior, automated checks for repeatable application assertions, and bounded benchmarks for local performance observations. [Test strategy](docs/test-strategy.md) · [Traceability](docs/requirements-traceability.md)

## Testing architecture

| Layer | Tooling | Location |
| --- | --- | --- |
| Human test design and execution | Requirement-linked cases, test checklists and triage | [Manual suites](manual-testing/test-cases/README.md) |
| Browser and functional regression | Playwright and Selenium | [Playwright](automation/playwright/README.md) · [Java QA module](automation/java-qa/README.md) |
| API | Postman/Newman and REST Assured | [Postman](api-testing/postman/README.md) · [REST Assured](api-testing/rest-assured/README.md) |
| Framework and database | Maven, JUnit 5, Mockito and read-only JDBC | [Database integrity](database-testing/integrity-tests/README.md) |
| Defensive checks and benchmark | Python, ZAP passive import, Apache JMeter | [Security](security-testing/README.md) · [Performance](performance-testing/jmeter/README.md) |
| Validation and evidence | GitHub Actions, Python and sanitized HTML/Markdown | [Workflow guide](.github/workflows/README.md) · [Automated inventory](docs/automated-test-inventory.md) |

`docs/` holds plans, traceability and summaries. `fixtures/` contains reviewed manifests and guarded runners. `reports/` contains shareable summaries. Screenshots, traces, sessions and raw logs stay in ignored local storage.

## Environment and execution

Use Java 25 and Maven for the tested toolchain. The Java module targets Java 21. Node 22 is configured in CI. Python 3.12 runs the repository checks and reports. Start with database-free commands from the repository root.

```sh
python3 scripts/repo-checks.py validate
python3 scripts/repo-checks.py scan --history
node scripts/validate-node.mjs playwright
node scripts/validate-node.mjs postman
mvn -B -f automation/java-qa/pom.xml -Dtest=FrameworkUnitTest test
```

Live checks require the verified [isolated environment](docs/test-environment.md), existing [synthetic fixtures](fixtures/README.md), and approved local sessions. Copy `.env.example` to an ignored local file as needed. The live runners enforce the reviewed loopback endpoints and load fixture credentials privately. Select matching local Chromium and ChromeDriver paths for Selenium.

```sh
mvn -f automation/java-qa/pom.xml test
npm --prefix automation/playwright install
npm --prefix automation/playwright exec -- playwright install chromium
npm --prefix automation/playwright test
npm --prefix api-testing/postman install
npm --prefix api-testing/postman test
python3 scripts/consolidate.py --local --output reports/consolidated
```

Use the [bounded performance procedure](performance-testing/jmeter/README.md) and [security procedure](security-testing/README.md) for separate runs. Disposable write runners require explicit scope authorization and refuse replay.

## Verified results

The targeted beta run passed 36 upstream frontend fixture tests and 11 upstream backend tests. Three independent profile-contract checks and nine QA framework unit tests also passed. Historical browser, API, security and benchmark results below retain their original runtime attribution.

- **Human execution:** 2 PASS and 25 NOT RUN. Responsive usability and keyboard navigation remain the focused human batch.
- **Automated execution:** The latest REST Assured suite passed 18/18 and the framework unit suite passed 9/9. See the [consolidated HTML report](reports/consolidated/index.html) and [Markdown summary](reports/consolidated/summary.md) for suite timestamps and results. Suites overlap, so counts are reported per framework.
- **Performance:** JMeter completed 165 local GET samples with zero errors. The 5-user short sustained stage observed P95 **28 ms** and **4.65 requests/s**. [Workload and metrics](reports/test-results/batch-4-performance.md)
- **Security:** Scope covers known authentication and permission controls, tenant isolation, headers, CORS, logout and passive observations. Expired-token runtime verification and application invitation email delivery remain blocked. [Security assessment](reports/test-results/batch-4-security.md) · [Offline ZAP procedure](security-testing/zap/README.md)

**Requirements:** 19 full and 5 partial across 24 cataloged requirements. Case-level evidence and remaining variation are tracked in the [matrix](docs/requirements-traceability.md). The [test summary](docs/test-summary-report.md) keeps historical batches and human execution separate.

## CI and publication

The database-free workflow validates the repository, scans for secrets, runs framework unit tests, checks Playwright and Postman files, and generates sanitized reports. A distinct manual workflow requires a preconfigured isolated runner, explicit opt-in, and an approved workspace. GitHub-hosted runners have no path to the Mac's loopback services. The workflows have been validated locally. Fresh live QA automation still needs Docker and newly provisioned Auth and Mailpit fixtures. [Database-free CI runs](https://github.com/kaviigfr/ProjectFlow-QA/actions/workflows/ci.yml) · [Workflow guide](.github/workflows/README.md)

Local benchmarks apply to the reviewed runtime and fixture workload. Production capacity and deployment behavior remain unassessed. The [publication audit](docs/public-release-audit.md) and [release procedure](docs/publication-procedure.md) record the publication checks.

## Licensing

Copyright © 2026 Kavija Abesinghe. The MIT grant applies to five Java QA framework files. ProjectFlow application source remains under AGPL-3.0-only and external tools and dependencies retain their upstream terms. [MIT notice and exact scope](docs/framework-mit-license.txt) · [Publication clearance](docs/publication-clearance.md)
