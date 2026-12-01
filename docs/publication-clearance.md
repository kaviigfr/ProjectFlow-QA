# Publication clearance checklist

**Status** Private release candidate. Publication rights and actual license application remain pending. The MIT preference covers independently authored QA framework code whose ownership is confirmed.

| Class | Materials | Clearance or fallback |
| --- | --- | --- |
| A · Independently authored candidates | QA framework helpers, validation and report generators, workflow orchestration and test infrastructure. The exact proposed MIT file list is below. | Confirm ownership and contributor agreements. Separate generic tools from ProjectFlow assertions if the latter cannot be published. |
| B · ProjectFlow-specific materials | Manual cases, requirement descriptions, architecture, route and API contracts, application-linked fixtures and browser/API assertions, and application references. | Clear the project name and source-derived descriptions with the rights holder. If unavailable, propose an anonymized example with generic use cases, endpoints, and synthetic data. |
| C · Third-party materials | Dependency references and metadata, workflow actions, tool documentation references, and badges. | Preserve upstream attribution and any applicable notices. The portfolio references external packages. Review redistributable assets before bundling any. |
| D · Explicit permission required | Team-owned or source-derived text, runtime fingerprints, security findings, performance results, sanitized evidence that reveals app behavior or configuration, and any team-owned branding or screenshots proposed for publication. | Obtain permission per evidence type. If unavailable, propose removing fingerprints and platform details, anonymizing results and findings, or excluding the affected material from the publishable history after approval. |

## Exact proposed MIT scope

The following source files are independently authored framework candidates. The proposed grant applies only to this list after confirming ownership and clearing any application-specific references they contain.

- `automation/java-qa/src/main/java/qa/AuthClient.java`
- `automation/java-qa/src/main/java/qa/Environment.java`
- `automation/java-qa/src/main/java/qa/FixtureData.java`
- `automation/java-qa/src/main/java/qa/ResponseChecks.java`
- `automation/java-qa/src/test/java/qa/FrameworkUnitTest.java`

The [draft MIT text](proposed-mit-license.txt) records the proposed holder Kavija Abesinghe (2026). If approved, publish the final notice with an explicit file scope. The proposal excludes application source, ProjectFlow-specific documentation and results, team materials, and upstream packages and notices. [MIT license reference](https://opensource.org/license/mit)

## Before publication

- [ ] Confirm ownership and permission to license each file in the MIT list. Confirm the holder, year, and exact final license placement.
- [ ] Obtain clearance to publish the ProjectFlow name, source-derived requirements and API descriptions, architecture, and app-linked automation.
- [ ] Obtain clearance for runtime provenance, passive security observations, benchmark data, and each shareable evidence class.
- [ ] If clearance is unavailable, approve a concrete generalization, redaction, or exclusion plan and review the complete candidate history afterward.
- [ ] Review third-party notices, then authorize publication of the exact verified candidate separately.

No effective license was applied. The holder and year are supplied. File-level ownership and the final grant remain pending.


## Review against the official beta

The [application license](https://github.com/kaviigfr/ProjectFlow/blob/v1.0.0-beta.1/LICENSE)
covers the application's original source under AGPL-3.0-only. References to
its public release, interoperable API calls and independent assertions do
not establish that any copied or adapted material may be licensed as MIT.
Retain upstream notices wherever such material is included. The new
[profile contract suite](../automation/contract/profile-update.test.mjs)
imports the public application module from a separate checkout at runtime.
It does not redistribute an application module. Keep it outside the generic
MIT framework list pending clearance of ProjectFlow-specific automation.

| Material | Publication decision |
| --- | --- |
| Five framework files identified above | Exact proposed MIT scope. Confirm independent ownership and clear embedded application references before applying the grant. |
| Application-specific test cases, framework adapters and contract documentation | Confirm provenance and publication rights. Public application source is available on its own terms. Apply AGPL-compatible handling if copied or adapted covered material is identified. |
| Security and performance evidence | Historical reports are sanitized summaries with local workload limits. Obtain clearance for public result disclosure and runtime details or explicitly approve historical removal. |
| Runtime fingerprints and fixture evidence | Raw evidence stays private. Coordinated permission is still needed for the tracked sanitized summaries and runtime fingerprint details. |
| Third-party tooling and dependencies | External packages remain under upstream terms. No dependency binaries are tracked. |
