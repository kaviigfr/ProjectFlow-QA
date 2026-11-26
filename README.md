# ProjectFlow QA

An independent QA engineering portfolio for ProjectFlow. This repository holds quality planning, test design, and the scaffolding for future test suites and evidence. The application and its runtime are managed separately.

## QA objectives

- Trace critical user workflows and business rules from approved requirements to tests and evidence.
- Make test execution repeatable with documented environments, data, and expected outcomes.
- Surface regressions and release risks with reproducible evidence and clear defect reports.
- Protect test credentials, tenant data, and sensitive artifacts throughout the QA lifecycle.

## Application architecture

| Component | Isolated local address | QA focus |
| --- | --- | --- |
| Frontend | `http://localhost:53000` | User journeys, UI behavior, accessibility, and browser compatibility |
| Backend | `http://127.0.0.1:58080` | API behavior, input validation, and access-control expectations |
| Local Auth | `http://localhost:58000` | Isolated identity and token issuer |
| Mailpit | `http://127.0.0.1:58025` | Isolated Auth email capture |

These addresses are the supplied QA configuration. The [traceability matrix](docs/requirements-traceability.md) cites the reviewed implementation. The [environment report](reports/test-results/environment-verification.md) records differences between that revision and the isolated runtime workspace.

## Testing scope and methodologies

| Area | Planned approach |
| --- | --- |
| Manual | Risk-based smoke and regression checks, exploratory charters, boundary values, and equivalence partitioning |
| UI automation | Stable user-facing journeys with controlled fixtures, clear assertions, and isolated browser sessions |
| API | Contract and behavior checks using documented routes and expected success and error responses |
| Database | Read-only checks for data consistency and constraints. Migration checks require a disposable database and separate authorization. |
| Security | Verify expected authentication, permissions, and tenant isolation using approved test accounts and synthetic records |
| Performance | Establish workload and thresholds with stakeholders before running a baseline in an approved environment |

Phase 3 adds verified local topology, a guarded fixture runner, and a prioritized functional test guide. Authenticated execution and persistent fixture setup require explicit approval.

## Technology stack

| Tooling | Status |
| --- | --- |
| Markdown, Git ignore rules, environment template | Implemented |
| Postman/Newman and REST Assured | Isolated API regression |
| Playwright and Selenium | Isolated browser regression |
| SQL | Planned for database validation, pending confirmation of the schema and dialect |
| Apache JMeter | Planned for performance testing |
| GitHub Actions | Workflow directory prepared. CI configuration is planned. |

## Repository structure

```text
ProjectFlow-QA/
├── README.md
├── .gitignore
├── .env.example
├── docs/
│   ├── test-plan.md
│   ├── test-strategy.md
│   ├── requirements-traceability.md
│   ├── test-summary-report.md
│   ├── test-environment.md
│   ├── test-data-management.md
│   └── test-execution-guide.md
├── fixtures/
│   ├── README.md
│   ├── manifest.json
│   └── provision.py
├── manual-testing/
│   ├── test-cases/
│   ├── test-scenarios/
│   ├── bug-reports/
│   └── checklists/
├── api-testing/
│   ├── postman/
│   └── rest-assured/
├── automation/
│   ├── playwright/
│   └── selenium/
├── database-testing/
│   ├── validation-queries/
│   ├── integrity-tests/
│   └── migration-tests/
├── security-testing/
│   ├── authentication/
│   ├── authorization/
│   └── tenant-isolation/
├── performance-testing/
│   └── jmeter/
├── reports/
│   ├── test-results/
│   ├── screenshots/
│   └── defect-reports/
└── .github/
    └── workflows/
```

## Environment setup

1. From the repository root, create a local configuration file if one does not already exist.

   ```sh
   test -e .env || cp .env.example .env
   ```

2. Keep the supplied frontend, backend, Auth, and Mailpit URLs for isolated QA work. Existing service startup and lifecycle are managed outside this repository.
3. Leave credential fields blank until a test requires an approved, least-privilege QA identity. Keep local secrets in ignored files and CI secrets in the CI secret store when workflows are introduced.

The environment template documents configuration names for future tooling. Each runner will need to load its configuration explicitly.

## Test execution

Start with the [test plan](docs/test-plan.md), [test strategy](docs/test-strategy.md), and [manual suite](manual-testing/test-cases/README.md). Confirm case prerequisites before running them and record observed outcomes and sanitized evidence in the run summary. Use the [environment preflight](docs/test-environment.md), [fixture guide](fixtures/README.md), and [manual execution guide](docs/test-execution-guide.md). The [test summary](docs/test-summary-report.md) separates human results from automated checks. The [Playwright batch](automation/playwright/README.md) runs isolated browser and authenticated GET checks. See the [accelerated execution strategy](docs/accelerated-execution.md) for pending write approvals and human testing. The [Java QA module](automation/java-qa/README.md) adds Selenium, REST Assured, independent framework unit tests and PostgreSQL integrity checks. CI jobs are planned.

## Implementation roadmap

1. **Phase 1 · Foundation (implemented).** Repository layout, QA templates, local configuration example, and ignore rules.
2. **Phase 2 · Requirements and manual QA (implemented with execution pending).** Source-backed traceability, manual suites, checklists, defect template, and initial HTTP smoke evidence are available. Browser and authenticated execution remain pending.
3. **Phase 3 · Environment and functional readiness (implemented).** Verify the isolated service topology, prepare guarded fixture tooling, and expand the manual suite. Fixture provisioning and human execution await approval.
4. **Phase 4 · Functional execution and automation (planned).** Provision approved fixtures, run manual smoke and regression, and prioritize API and browser automation and CI reporting. Extend coverage after environments and targets are agreed.
