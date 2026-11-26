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

These addresses are the supplied QA configuration. The Phase 2 [traceability matrix](docs/requirements-traceability.md) cites the reviewed implementation, and the [smoke record](reports/test-results/initial-smoke.md) identifies the isolated runtime used for HTTP probes.

## Testing scope and methodologies

| Area | Planned approach |
| --- | --- |
| Manual | Risk-based smoke and regression checks, exploratory charters, boundary values, and equivalence partitioning |
| UI automation | Stable user-facing journeys with controlled fixtures, clear assertions, and isolated browser sessions |
| API | Contract and behavior checks using documented routes and expected success and error responses |
| Database | Read-only checks for data consistency and constraints. Migration checks require a disposable database and separate authorization. |
| Security | Verify expected authentication, permissions, and tenant isolation using approved test accounts and synthetic records |
| Performance | Establish workload and thresholds with stakeholders before running a baseline in an approved environment |

Phase 2 adds source-backed requirements, manual cases, and credential-free HTTP smoke observations. Authenticated execution requires approved local accounts and fixtures.

## Technology stack

| Tooling | Status |
| --- | --- |
| Markdown, Git ignore rules, environment template | Implemented |
| Postman and REST Assured (Java) | Planned for API testing |
| Playwright and Selenium | Planned for browser testing |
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
│   └── test-summary-report.md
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

2. Keep the supplied frontend and backend URLs for isolated QA work. Existing service startup and lifecycle are managed outside this repository.
3. Leave credential fields blank until a test requires an approved, least-privilege QA identity. Keep local secrets in ignored files and CI secrets in the CI secret store when workflows are introduced.

The environment template documents configuration names for future tooling. Each runner will need to load its configuration explicitly.

## Test execution

Start with the [test plan](docs/test-plan.md), [test strategy](docs/test-strategy.md), and [manual suite](manual-testing/test-cases/README.md). Confirm case prerequisites before running them and record observed outcomes and sanitized evidence in the run summary. The [Phase 2 summary](docs/test-summary-report.md) separates manual design coverage from automated HTTP smoke execution. Automation suites and CI jobs are planned.

## Implementation roadmap

1. **Phase 1 · Foundation (implemented).** Repository layout, QA templates, local configuration example, and ignore rules.
2. **Phase 2 · Requirements and manual QA (implemented with execution pending).** Source-backed traceability, manual suites, checklists, defect template, and initial HTTP smoke evidence are available. Browser and authenticated execution remain pending.
3. **Phase 3 · Manual execution, automation, and CI (planned).** Approve disposable fixtures, execute the manual smoke suite, and use its findings to prioritize API and browser automation and CI reporting.
4. **Phase 4 · Extended coverage (planned).** Add database integrity and migration checks, access-control regression checks, and a performance baseline once targets and environments are agreed.
