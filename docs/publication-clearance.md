# Publication clearance

On December 1, 2026, Kavija Abesinghe confirmed ownership of the five independently authored framework files below, approved the scoped MIT grant, and authorized publication of the sanitized QA portfolio. The clearance covers ProjectFlow-specific test documentation and sanitized historical QA evidence to the extent the author holds publication rights. Materials with unresolved rights are excluded.

## MIT grant

The [scoped MIT notice](framework-mit-license.txt) contains the full grant, copyright notice, and exact file list. Copyright © 2026 Kavija Abesinghe.

- [`automation/java-qa/src/main/java/qa/AuthClient.java`](../automation/java-qa/src/main/java/qa/AuthClient.java)
- [`automation/java-qa/src/main/java/qa/Environment.java`](../automation/java-qa/src/main/java/qa/Environment.java)
- [`automation/java-qa/src/main/java/qa/FixtureData.java`](../automation/java-qa/src/main/java/qa/FixtureData.java)
- [`automation/java-qa/src/main/java/qa/ResponseChecks.java`](../automation/java-qa/src/main/java/qa/ResponseChecks.java)
- [`automation/java-qa/src/test/java/qa/FrameworkUnitTest.java`](../automation/java-qa/src/test/java/qa/FrameworkUnitTest.java)


## Application and third-party material

- The [official ProjectFlow beta license](https://github.com/kaviigfr/ProjectFlow/blob/v1.0.0-beta.1/LICENSE) governs the application's original source under AGPL-3.0-only. The application maintains its own source and license. The QA contract suite loads a module from a separate upstream checkout at runtime.
- ProjectFlow-specific QA documentation, test automation outside the five listed files, and sanitized results are outside the MIT grant. Source references attribute application behavior to the upstream project.
- Referenced dependencies and tools retain their upstream licenses and notices. The portfolio contains QA source and documentation. [Dependency attribution and audit](public-release-audit.md)
- The historical evidence documents the staged runtime separately from exact-beta regression. Raw fixtures, traffic, screenshots, traces, credentials, and logs stay private. [Evidence boundaries](official-beta-compatibility.md)
