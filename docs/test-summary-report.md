# ProjectFlow QA test summary

## Coverage and execution

The [traceability matrix](requirements-traceability.md) catalogs 24 source-backed requirements in 15 modules. The [manual suite](../manual-testing/test-cases/README.md) contains 27 cases, including five Phase 3 additions. Design coverage is 24/24 requirements and executed manual coverage is 0/24.

| Workstream | Checks | Attempted | PASS | FAIL | BLOCKED | NOT RUN |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Manual functional suite | 27 | 0 | 0 | 0 | 0 | 27 |
| Phase 3 automated environment probes | 8 | 8 | 6 | 0 | 2 | 0 |
| Phase 2 automated HTTP smoke probes | 4 | 4 | 4 | 0 | 0 | 0 |

Phase 3 probes began November 27, 2026 at 00:36:59 +05:30. The two blocked observations returned HTTP 401 on unauthenticated readiness or health paths. The backend public health endpoint reported UP, Auth published an ES256 public key, and Mailpit reported ready. No product defects were confirmed. See the [Phase 3 environment evidence](../reports/test-results/environment-verification.md) and [Phase 2 smoke evidence](../reports/test-results/initial-smoke.md).

## Limitations and next gate

The isolated runtime source copy differs from the reviewed revision. Exact compiled provenance and functional Auth/email delivery still need confirmation. No human executed the manual cases, and Phase 3 performed no fixture writes or service changes. The fixture plan ran offline. A mocked API simulation exercised the membership gate, initial provisioning, repeat apply without duplicate writes, and read-only verification. Authenticated application integration remains untested.

Obtain approval for the precise namespace and local write scope in the [fixture management plan](test-data-management.md). Then provision and verify the baseline and follow the [prioritized manual execution guide](test-execution-guide.md). Release sign-off remains pending human execution and review.

## Phase 4A fixture preflight

Provisioning for `pfqa-202611270001` was blocked before any write. The running backend uses development invitation links and its outbox worker is disabled, so the required Mailpit delivery path for application invitations is unavailable. The six read-only HTTP probes returned their expected responses, and namespace collision counts were zero for Auth addresses, profile labels, and organization slugs. All 27 manual cases remain NOT RUN. See the [sanitized fixture preflight evidence](../reports/test-results/fixture-provisioning.md) and the [27-case human execution sequence](test-execution-guide.md).

## Phase 4B fixture preflight

Development links are approved and the manifest now contains exactly four Tenant A conversations and twelve messages. Seven automated read-only HTTP probes returned responses. Backend health, local Auth keys, Mailpit readiness, and anonymous API denial were observed. A sign-in response comparison confirmed a password-update banner in the served runtime that is absent from the reviewed source, triggering the authentication provenance stop condition. No fixture resources were created. Account confirmation, authenticated fixture verification, and all 27 manual cases remain NOT RUN. Application invitation email delivery remains BLOCKED. See the [Phase 4B preflight](../reports/test-results/fixture-provisioning.md#phase-4b-preflight--fix-20261127-02).

## Phase 4C fixture verification

The [staged runtime review](qa-runtime-baseline.md) resolved the authentication provenance gate for the isolated QA variant. The automated [fixture run](../reports/test-results/fixture-provisioning.md#phase-4c-provisioning--fix-20261127-03) confirmed all six Mailpit account confirmations and authenticated profiles, both organizations, four development-link invite acceptances, three projects, twelve tasks, three sprints, four conversations and twelve persisted messages. Role membership, fixture runner verification, and selected chat and tenant access denials passed. Application invitation email delivery remains BLOCKED. All 27 human cases remain NOT RUN, and executed manual coverage remains 0/24. No product defects were confirmed by the fixture run.

## Phase 5 manual execution baseline

On 2026-11-27 at 01:05:18 +05:30 (Asia/Colombo), credential-free GETs to the isolated sign-in, backend health, Auth public keys, and Mailpit readiness endpoints returned HTTP 200. Read-only PostgreSQL checks verified successful Flyway migrations V1–V10 and the existing `pfqa-202611270001` namespace with six confirmed Auth/profile mappings, both tenants and their expected role counts, four accepted invitations, three projects, twelve tasks, three sprints, four conversations, and twelve messages. Verification created no sessions or fixture records.

### Human execution to date

| Designed | Executed | PASS | FAIL | BLOCKED | NOT RUN | Pass rate |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 27 | 2 | 2 | 0 | 0 | 25 | 100% (2/2) |

Case execution coverage is 2/27 (7.4%). One of 24 requirements has at least one executed manual case (4.2%). Both mapped manual cases for REQ-AUTH-001 have passed.

[TC-AUTH-001](../manual-testing/test-cases/auth.md#tc-auth-001--inspect-the-public-sign-in-page) passed on the isolated signed-out sign-in page. The tester reported that the expected heading, both blank fields, and sign-in action were visible, with no visible errors and no defects. No credentials were submitted. Credential validation and authentication remain untested by this case.

The reported screenshot exists at `reports/screenshots/TC-AUTH-001.png` and is ignored by Git. Its filesystem modification timestamp is 2026-11-27 01:08:43 +05:30. Tester execution timestamp and browser version are unconfirmed. The result was recorded on 2026-11-27 at 01:14:18 +05:30 (Asia/Colombo). Application invitation email delivery remains BLOCKED.


[TC-AUTH-003](../manual-testing/test-cases/auth.md#tc-auth-003--reject-an-incorrect-password-and-allow-valid-sign-in) passed both tester-operated scenarios as Owner A. The incorrect password was rejected and the sign-in fields cleared. The correct password opened Tenant A with authenticated status and the OWNER role. The tester observed two projects, four members, one accessible workspace, and no visible errors. No defects were reported. The negative and positive PNGs exist under `reports/screenshots/` and are ignored by Git. Their filesystem modification times are 2026-11-27 01:20:42 and 01:24:51 +05:30, respectively. Exact execution time and browser version are unconfirmed. The result was recorded on 2026-11-27 at 01:25:23 +05:30.

## Accelerated automated execution

The [isolated Playwright run](../reports/test-results/playwright-readonly.md) recorded 10 PASS, 0 FAIL and 0 BLOCKED in the final batch. Six browser checks and four authenticated GET checks covered nine distinct case mappings and exercised eight of 24 requirements (33.3%) with full or subset assertions. Admin A saw Member A1, and the row lacked Change role. Two earlier My Tasks locator failures were diagnosed as harness issues and passed after corrections. No product defect was confirmed.

Human execution remains two PASS and 25 NOT RUN. Automated results are excluded from manual coverage and pass rate. Application invitation email delivery remains BLOCKED. The [accelerated execution strategy](accelerated-execution.md) classifies all 25 remaining cases and records one pending approval scope for the disposable write batch.

## Accelerated Batch 2

| Automated suite | PASS | FAIL | BLOCKED |
| --- | ---: | ---: | ---: |
| Approved disposable API stage checks | 20 | 0 | 0 |
| Final Playwright browser and GET regression | 15 | 0 | 0 |
| Final Newman requests | 14 | 0 | 0 |

Newman passed 27 assertions. The first Batch 2 browser run had three locator or timing failures. All passed after locator corrections on the final read-only rerun. The original fixture snapshot matched before provisioning, after the disposable batch, and after regression. No confirmed product defects were recorded. See the [sanitized Batch 2 evidence](../reports/test-results/accelerated-batch-2.md) and [automated inventory](automated-test-inventory.md).

Automated evidence covers 24/24 requirements, with 11 full and 13 partial mappings. Untested variants are recorded in the matrix. The remaining human judgment batch is responsive usability and keyboard navigation. Human execution remains 2 PASS and 25 NOT RUN. Application invitation email delivery remains BLOCKED. [Traceability](requirements-traceability.md) · [Defect register](../manual-testing/bug-reports/defect-register.md)

## Accelerated Batch 3

| Java suite | PASS | FAIL or error | Skipped |
| --- | ---: | ---: | ---: |
| Selenium WebDriver | 8 | 0 | 0 |
| REST Assured | 11 | 0 | 0 |
| JUnit 5 and Mockito QA framework | 9 | 0 | 0 |
| PostgreSQL JDBC integrity | 8 | 0 | 0 |

The final build passed all 36 checks. The original fixture snapshot matched in JDBC and again in an independent post-run check. Earlier HTTP preflight and Selenium locator errors cleared after tooling corrections. No product defect was confirmed. See the [Java evidence](../reports/test-results/accelerated-batch-3.md) and [original application test review](application-test-review.md).

Coverage is 12 full and 12 partial requirements. No new unique requirements were counted. Human execution remains 2 PASS and 25 NOT RUN. Application invitation email delivery remains BLOCKED. [Traceability](requirements-traceability.md) · [Coverage gaps and approval scope](java-coverage-gaps.md)

## Accelerated Batch 4

The approved disposable API work passed all seven stages in pfqa-202611270003. Post-run read-only snapshots matched both previous namespaces. Regression passed 39 Java checks, 15 Playwright checks, and 14 Newman requests. No confirmed product defects were recorded. [Batch 4 evidence](../reports/test-results/accelerated-batch-4.md)

The standalone security suite recorded **13 PASS, 0 FAIL, 1 BLOCKED, and 1 NOT RUN**. Browser logout passed in Selenium. No vulnerability was confirmed in the tested scope. Expired-token runtime testing was blocked by the lack of a genuine expired fixture token. ZAP passive scanning was not run because ZAP was unavailable. [Security assessment](../reports/test-results/batch-4-security.md)

Apache JMeter completed **165 samples with zero errors** using 1, 3 and 5 users across three bounded stages. The sustained stage observed P95 28 ms and throughput 4.65 requests/s. These are local measurements. [Performance report](../reports/test-results/batch-4-performance.md)

Automated coverage is **18 full and 6 partial** across the same 24 requirements. Human results remain **2 PASS, 25 NOT RUN**. Responsive usability and keyboard assessment remain pending. Application invitation email delivery remains BLOCKED. [Traceability](requirements-traceability.md)

## Accelerated Batch 5

Local Actionlint validation passed both workflows. All database-free CI equivalent checks completed, including nine QA framework unit tests and report generation. No GitHub-hosted workflow run has been verified. REST Assured passed all 16 tests, including three new coverage checks, and the previous fixture snapshots matched. [Batch 5 evidence](../reports/test-results/accelerated-batch-5.md)

The network-disabled ZAP 2.17.0 container completed offline analysis of five anonymous responses. Five passive alert types were reviewed as observations or candidate findings. No new vulnerability was confirmed. Genuine expired-token verification and application invitation email delivery remain BLOCKED. Performance evidence remains the prior bounded JMeter run. [ZAP assessment](../reports/test-results/batch-5-zap.md) · [Consolidated report](../reports/consolidated/summary.md)

Coverage is 19 full and five partial across the same 24 requirements. Human results remain 2 PASS and 25 NOT RUN. [Focused human batch](test-execution-guide.md#remaining-human-usability-batch)

## Batch 6 release review

The database-free CI equivalents passed locally. REST Assured passed 18 tests, including two new read-only cases for sprint completion attribution and analytics tenant scope. Both previous fixture snapshots matched. Human execution remains 2 PASS and 25 NOT RUN. Coverage remains 19 full and five partial. [Batch 6 evidence](../reports/test-results/accelerated-batch-6.md) · [Exact gaps](release-coverage.md)

The release audit and procedure document the Git identity, permission, and license decisions. GitHub-hosted workflow execution remains unverified. [Release audit](public-release-audit.md) · [Publication procedure](publication-procedure.md)

## December 1 official beta review

Exact-beta supplemental checks passed 36 frontend and 11 backend tests. The independent QA profile contract passed 3 tests and the QA framework passed 9. Historical results and human execution totals retain their original scope. See [beta results](official-beta-compatibility.md).
