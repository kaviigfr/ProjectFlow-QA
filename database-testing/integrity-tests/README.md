# PostgreSQL fixture integrity

The [Java module](../../automation/java-qa/README.md) runs scoped JDBC integrity tests against the local PostgreSQL port 56432 only. It uses the existing runtime role for fixture checks and the existing migration role for Flyway history. Both connections enforce read-only transactions and a statement timeout. The test suite checks validated foreign keys, tenancy, ownership, memberships, project/task/sprint relationships and message sender participation.

The original namespace is compared with the pre-write Batch 2 snapshot. The snapshot excludes session state. The disposable namespace is verified by resource counts and relationship checks. No users, schema objects or fixture records are created by the database suite.

```sh
mvn -f automation/java-qa/pom.xml -Dtest=DatabaseIntegrityTest test
```
