# Selenium browser regression

The [independent Java module](../java-qa/README.md) runs the Selenium suite. It requires matching local Chromium and ChromeDriver binaries. It verifies public controls, authenticated overview, Admin member controls, project navigation, My Tasks project filtering, browser-local theme persistence and cross-tenant workspace behavior.

Tests use page methods, explicit waits and fixture-specific controls. Browser contexts are separated by account. Test assertions are read-only and the local sign-in is authorized. Failure screenshots are private. To run this suite alone, use:

```sh
mvn -f automation/java-qa/pom.xml -Dtest=SeleniumRegressionTest test
```
