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
