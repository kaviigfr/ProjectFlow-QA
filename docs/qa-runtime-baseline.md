# Phase 4C isolated QA runtime baseline

**Baseline** Staged ProjectFlow runtime inspected on 2026-11-27, with source comparison against `00a7c8c5fdad1f68b2c547f95aeee9eddd143d12`.

The running Java process uses staged `target/classes`. The frontend uses a Next.js development runtime with an on-disk sign-in route artifact. Both process working directories match the isolated apps manifest. The staged workspace lacks Git metadata and an immutable build identifier. Fingerprints identify files and artifacts inspected on disk. They do not establish exact linkage to the bytes loaded by each process.

## Five differences in tracked source

| File | Exact change and QA effect |
| --- | --- |
| `frontend/src/app/login/page.tsx` | Imports the recovery dependency factory, accepts a password query parameter, passes recovery availability and the password-update display flag to the sign-in form. Existing configuration, confirmation, and invitation flags remain. |
| `frontend/src/components/auth-form.tsx` | Adds two optional display flags. The password-updated status and conditional Forgot password link render only in sign-in mode. The existing form action and fields are unchanged. |
| `BackendApplicationTests.java` | Lacks the My Tasks and Organization Activity service mocks supplied by the reviewed test slice. This is a test fixture difference. |
| `Es256AuthenticationTests.java` | Lacks the same two MVC service mocks. This is a test fixture difference and does not change the production JWT verifier. |
| `CollectionPaginationIntegrationTests.java` | Lacks the My Tasks helper and three integration tests for scope, pagination/filter binding, and revocation/status rules. It also lacks the Activity helper and three tests covering scope and event projection, pagination and deleted boundaries, and manager-only invitation activity with redaction. This reduces local regression evidence. |

The staged workspace also contains password-recovery pages, handlers, and helpers beyond the reviewed commit. The recovery update success response points to the sign-in query state above. The banner is therefore part of the password-recovery UI. It can render without a recovery operation, so it is display text only and cannot serve as evidence of a successful reset.

## Security and requirement impact

- **REQ-AUTH-001** gains a display-only recovery variation in this baseline. The signed-out comparison confirmed the banner. Registration, sign-in, and the standard confirmation callback are unchanged in the compared source. Password recovery itself remains outside fixture execution.
- Source review found no authentication bypass in the changed sign-in UI. Recovery is gated by development and local configuration. The recovery grant requires a provider-validated recovery exchange, an authenticated confirmed user, and a short-lived signed grant bound to that user and session before a password update.
- Backend production sources in the tracked comparison match byte-for-byte. The backend still validates signed JWTs against the local issuer and applies membership and object scope to organization, task, and chat operations. The test differences affect confidence in regression evidence for **REQ-MYT-001**, **REQ-ACT-001**, and relevant scope/permission assertions under **REQ-SEC-001**. Source review does not substitute for runtime role and tenant checks.
- Backend health and anonymous API denial were checked on the runtime. No end-to-end password recovery behavior or general security assurance is claimed.

## SHA-256 fingerprints

| Compared source | Reviewed revision | Staged workspace |
| --- | --- | --- |
| `BackendApplicationTests.java` | `798f7a872bf20b21b3dd991a0aa707972e303fa34208ff7ab91b9f256c149471` | `81abb86be7938efd7cfc765f599dcce5a5a0e0f15a884c446d18624fbc6db7a2` |
| `CollectionPaginationIntegrationTests.java` | `2d65a81eb136acaf0d67e356861ee506965cb22340419433ae28cb0472251ac3` | `6dae6ac2e466a54a8eecf41f72e67db2b4104abe99e4fb63323025743430e413` |
| `Es256AuthenticationTests.java` | `1872a591dd16ea1957fb5d502ab559d95fe521a2acfb7207d40ac64fcb238e2b` | `a73121ae98eee5b4d610aae3449069980bc74ba1b10b16e5ba7908259f99968c` |
| `frontend/src/app/login/page.tsx` | `97e6b53509d928e87110c193839b0880a580b8275755d4375899a0a45c2263bf` | `dfd640add5168c9eb18a040b9c130eb1011b66a82e160d7ca9788a7109687ed7` |
| `frontend/src/components/auth-form.tsx` | `5ff19095203e0a65bd5004178ea2bd9a486969c82a892aed59cd8d57afffcc09` | `17b5a336faab309eb10c0b483e2b5b978534c9bb755efd42ad7912a774d5a0b7` |

| Staged file or artifact | SHA-256 |
| --- | --- |
| `password-recovery.ts` | `002e6740855ca87ea8c54bd1bb6d280a35239df6d53e803e47be9a543a0515ac` |
| `password-recovery-server.ts` | `a69467877da1a2267ca2b249296241cc3a297af6ee8855b17e313b815c548538` |
| `frontend/src/app/auth/actions.ts` | `cae8042a7bb5643ae47961f1a32296823d387b46c9a50ef8ede8e48465853a3b` |
| `frontend/src/app/auth/callback/route.ts` | `23041bcbdef7c19693eae1c4a41f10b6d68285bb76c912509f869556ef7bf285` |
| `frontend/.next/dev/server/app/login/page.js` | `16aec36f1795873c7143638b339066ea0f3417e152351fe951ff0f2a08b4c1e3` |
| `SecurityConfig.class` | `bea9b5f18ab7a8462056561316b47423036999b021c91669545811be18c1780d` |
| `ChatService.class` | `e569ef694fab94dfab0788c47c1a70c021ca90f1e2cb0394b673b397d02ecbfb` |

## Sanitized configuration

| Component | Verified configuration |
| --- | --- |
| Frontend and backend | Isolated loopback ports 53000 and 58080. Manifest matched both working directories. |
| Local Auth | Loopback port 58000, issuer path `/auth/v1`, ES256, auto-confirm disabled. |
| Database | Isolated loopback PostgreSQL port 56432. Flyway V1–V10 successful. |
| Mail | GoTrue isolated internal network, SMTP `mail:1025`, Mailpit UI port 58025, no inspected relay or forwarding configuration. |
| Invitations | Development links authorized. Worker remains disabled. Application invitation email remains BLOCKED. |

See the [fixture evidence](../reports/test-results/fixture-provisioning.md) for the boundary between reviewed behavior and executed checks.
