# Independent Java QA module

The module compiles for Java 21 and was executed on JDK 25.0.2 with Maven 3.10.0. The POM pins JUnit 5.13.4, Mockito 5.23.0, Selenium 4.34.0, REST Assured 5.5.5, and PostgreSQL JDBC 42.7.14.

| Area | Components |
| --- | --- |
| Independent framework | Exact loopback environment policy, confirmed fixture-account loader, injectable Auth transport, JSON shape checks |
| Framework unit tests | JUnit assertions and Mockito transport isolation |
| Browser | Selenium Chromium sessions, page methods, explicit waits and failure screenshots |
| API | REST Assured GET-only checks with one local password grant per used actor |
| Database | Read-only JDBC transactions, relationship checks and original fixture snapshot comparison |

From the repository root, select a local JDK 21 or newer and supply matching local Chromium and ChromeDriver paths. ChromeDriver must be installed before the run. The suite does not invoke an online driver manager.

```sh
export QA_CHROME_BINARY=/path/to/local/chrome
export QA_CHROMEDRIVER=/path/to/matching/chromedriver
mvn -f automation/java-qa/pom.xml test
```

Run one suite with `-Dtest=FrameworkUnitTest`, `-Dtest=SeleniumRegressionTest`, `-Dtest=ApiRegressionTest` or `-Dtest=DatabaseIntegrityTest`. The unit suite uses mocks and runs without the isolated stack. Live suites require the reviewed deployment and the two existing fixture namespaces. The live preflight checks backend health, anonymous denial, local ES256 keys, the frontend and Mailpit. Fixture credentials come from restricted ignored state. The only changes expected are approved Auth sessions and disposable browser-local preferences.

JUnit XML reports go under the ignored `target/surefire-reports/`. Selenium failure screenshots go under the restricted and ignored `fixtures/.local/java-selenium/`. Raw driver diagnostics may include fixture IDs, so share only the sanitized [Batch 3 report](../../reports/test-results/accelerated-batch-3.md).
