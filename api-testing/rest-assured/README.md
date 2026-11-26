# REST Assured regression

The [Java module](../../automation/java-qa/README.md) uses REST Assured against the isolated backend. It checks identity, memberships, projects, tasks, sprint details, role and tenant boundaries, DM participation, invitation activity filtering and notification read-state scope.

Application calls use GET only and follow no redirects. The independent Auth helper opens approved local sessions for the synthetic actors and keeps tokens in memory. The test suite asserts status codes and response structure without printing raw responses.

```sh
mvn -f automation/java-qa/pom.xml -Dtest=ApiRegressionTest test
```
