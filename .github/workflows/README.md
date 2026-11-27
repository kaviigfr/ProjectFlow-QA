# GitHub Actions workflows

[Database-free CI](ci.yml) has independent repository, redacted secret scan, Java framework unit, Playwright static and Postman static jobs. The report job combines the verified unit counts with catalog context. This workflow needs no deployment credentials, database, browser installation or local service access. Maven dependencies are cached against the POM. The workflow token has read-only contents access. Static Node jobs do not install dependencies.

[Isolated integration](isolated-integration.yml) is manual and main-branch only. It requires the repository opt-in variable `PROJECTFLOW_ISOLATED_ENABLED=true`, the exact confirmation `verified-local-projectflow`, a reviewed GitHub environment, and an already provisioned macOS runner labeled `projectflow-isolated`. Set `PROJECTFLOW_QA_WORKSPACE`, `PROJECTFLOW_CHROME_BINARY`, and `PROJECTFLOW_CHROMEDRIVER` only after authorizing and provisioning that environment. Use a clean matching checkout with private fixture state and the installed dependencies. The job validates the revision in place, retains ignored fixtures, and runs read-only suites. It does not upload integration artifacts.

Local equivalent commands are in the [README](../../README.md). Reproduce report generation with:

```sh
python3 scripts/consolidate.py --unit-only --output ci-reports/unit
python3 scripts/consolidate.py --ci-unit ci-reports/unit/unit.json --output ci-reports/public
```

The local workflow schema check uses Actionlint. GitHub-hosted execution, runner registration and hosted connectivity are unverified. Review environment protection and operator ownership before enabling the gated job.
