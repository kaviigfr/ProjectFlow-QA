# Public release audit

**Readiness** Publication authorized for the sanitized candidate, subject to final validation.

| Area | Finding |
| --- | --- |
| Remote | Local origin is the requested `https://github.com/kaviigfr/ProjectFlow-QA.git`. |
| Secrets | The redacted repository scanner checked current candidates, reachable Git blobs, commit messages, high-confidence credential patterns and exact local fixture values. The final scan found no matches. Pattern checks cannot rule out every secret format. |
| Personal information | The Batch 6 source history contained a non-noreply author and committer address in all 11 reachable commits, including nine on main. The exact GitHub noreply address was subsequently confirmed by the owner. The release clone is audited separately. The private source and backup retain original attribution. |
| Private data and generated assets | Scanned paths contained no tracked raw screenshots, traces, HAR, JTL, private fixture store, Node dependencies or Maven output. Reports use sanitized counts, synthetic aliases and loopback topology. |
| Original source | Compared QA code blobs against original ProjectFlow production source at the reviewed revision. No byte-identical code blobs were found. This check does not establish legal provenance of every snippet. Source references in QA documentation credit the reviewed implementation. |
| Licensing and attribution | The scoped MIT grant covers five independently authored Java framework files. Application source and external dependencies remain governed by upstream terms. The portfolio bundles no application source or dependency binaries. [Publication clearance](publication-clearance.md) |
| CI and evidence | Both workflows passed Actionlint 1.7.12 locally. Equivalent database-free checks ran locally. GitHub execution and isolated runner registration remain pending. |

Direct dependency metadata reviewed locally includes EPL-2.0 for JUnit, MIT for Mockito, BSD-2-Clause for PostgreSQL JDBC, and Apache-2.0 for Selenium, Jackson, Playwright and Newman. REST Assured is declared as a Maven dependency. JMeter and ZAP are external tools fetched from their project distributions. Review each upstream notice if distributing third-party binaries later.

The [publication procedure](publication-procedure.md) checks the approved release commit, GitHub noreply identity, repository history, and destination before pushing the sanitized branch.

The [official beta compatibility report](official-beta-compatibility.md) records the application pin and distinguishes verified beta tests from historical staged-runtime results.
