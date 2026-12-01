# Public release audit

**Readiness** Private release candidate. Publication rights, exact licensing rights, and push approval remain pending.

| Area | Finding |
| --- | --- |
| Remote | Local origin is the requested `https://github.com/kaviigfr/ProjectFlow-QA.git`. |
| Secrets | The redacted repository scanner checked current candidates, reachable Git blobs, commit messages, high-confidence credential patterns and exact local fixture values. The final scan found no matches. Pattern checks cannot rule out every secret format. |
| Personal information | The Batch 6 source history contained a non-noreply author and committer address in all 11 reachable commits, including nine on main. The exact GitHub noreply address was subsequently confirmed by the owner. The release clone is audited separately. The private source and backup retain original attribution. |
| Private data and generated assets | Scanned paths contained no tracked raw screenshots, traces, HAR, JTL, private fixture store, Node dependencies or Maven output. Reports use sanitized counts, synthetic aliases and loopback topology. |
| Original source | Compared QA code blobs against original ProjectFlow production source at the reviewed revision. No byte-identical code blobs were found. This check does not establish legal provenance of every snippet. Source references in QA documentation credit the reviewed implementation. |
| Licensing and attribution | The QA repository and reviewed original revision contain no root license file. Confirm rights to publish ProjectFlow-specific QA material and confirm eligibility for the scoped MIT proposal. Frameworks are referenced as external dependencies, with their own licenses. No application source, dependency binaries, or license grant is bundled. |
| CI and evidence | Both workflows passed Actionlint 1.7.12 locally. Equivalent database-free checks ran locally. GitHub execution and isolated runner registration remain pending. |

Direct dependency metadata reviewed locally includes EPL-2.0 for JUnit, MIT for Mockito, BSD-2-Clause for PostgreSQL JDBC, and Apache-2.0 for Selenium, Jackson, Playwright and Newman. REST Assured is declared as a Maven dependency. JMeter and ZAP are external tools fetched from their project distributions. Review each upstream notice if distributing third-party binaries later.

The release procedure keeps the source history and backup private. The publication rights review remains open. [Current sanitized report](../reports/consolidated/summary.md)


## License recommendation

Recommend **MIT** for the independently authored QA framework code once ownership and scope are confirmed. MIT is permissive and requires preservation of its copyright and permission notices in copies or substantial portions. No license was applied. [MIT license text](https://opensource.org/license/mit)

Third-party packages remain governed by their own terms. Retain upstream notices for any future redistribution. Confirm permission for the ProjectFlow name where applicable, source-derived route and behavior descriptions, team-owned QA artifacts, and publication of runtime fingerprints and summarized findings. The lack of matching source blobs does not establish permission. If material is restricted, exclude it from the publication history before release. [GitHub licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)

The [publication procedure](publication-procedure.md) uses the exact GitHub-issued address in a separately approved clone and verifies the unchanged release tree before a normal push.

The [clearance checklist and exact MIT candidate scope](publication-clearance.md) govern the release decision.

## Official beta candidate review

The candidate uses the confirmed GitHub noreply identity throughout its reachable
commit metadata. The public QA destination was empty when queried. The
[official app release](official-beta-compatibility.md) is public and has a verified
source pin. Historical evidence and program-specific assertions remain subject to
the [clearance checklist](publication-clearance.md). Trackable release-source
changes carry no raw traffic, credentials, screenshots, dumps or application
source.
