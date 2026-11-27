# Public release audit

**Readiness** Prepared for local review. Publication remains pending decisions on Git attribution privacy and licensing.

| Area | Finding |
| --- | --- |
| Remote | Local origin is the requested `https://github.com/kaviigfr/ProjectFlow-QA.git`. |
| Secrets | The redacted repository scanner checked current candidates, reachable Git blobs, commit messages, high-confidence credential patterns and exact local fixture values. The final scan found no matches. Pattern checks cannot rule out every secret format. |
| Personal information | The QA main history contains one non-noreply Git identity. Author and committer metadata would be visible in published history. Values are withheld here. Decide whether that identity may be public before publication. |
| Private data and generated assets | Scanned paths contained no tracked raw screenshots, traces, HAR, JTL, private fixture store, Node dependencies or Maven output. Reports use sanitized counts, synthetic aliases and loopback topology. |
| Original source | Compared QA code blobs against original ProjectFlow production source at the reviewed revision. No byte-identical code blobs were found. This check does not establish legal provenance of every snippet. Source references in QA documentation credit the reviewed implementation. |
| Licensing and attribution | The QA repository and reviewed original revision contain no root license file. Confirm rights to publish ProjectFlow-specific QA material and choose a QA license separately. Frameworks are referenced as external dependencies, with their own licenses. No application source, dependency binaries, or license grant is bundled. |
| CI and evidence | Both workflows have local syntax validation. Equivalent database-free checks ran locally. GitHub execution and isolated runner registration remain pending. |

Direct dependency metadata reviewed locally includes EPL-2.0 for JUnit, MIT for Mockito, BSD-2-Clause for PostgreSQL JDBC, and Apache-2.0 for Selenium, Jackson, Playwright and Newman. REST Assured is declared as a Maven dependency. JMeter and ZAP are external tools fetched from their project distributions. Review each upstream notice if distributing third-party binaries later.

No Git history was rewritten. Review the non-noreply identity and authorization to publish the QA material before pushing. [Current sanitized report](../reports/consolidated/summary.md)
