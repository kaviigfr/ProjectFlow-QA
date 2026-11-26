# Phase 3 environment verification

**Run** ENV-20261127-01
**Started** 2026-11-27 00:36:59 +05:30 (Asia/Colombo)
**Method** Read-only process and configuration inspection, loopback HTTP GETs, and PostgreSQL migration metadata queries.

## Identity and isolation

- Node and Java listeners on frontend 53000 and backend 58080 run under the local workspace user. Both process working directories match the isolated app manifest's runtime workspace. The manifest source root resolves to the original ProjectFlow checkout.
- Docker owns the loopback listeners for Auth 58000, Mailpit 58025, and PostgreSQL 56432. The bindings identify isolated stack services for Kong 2.8.1, Mailpit 1.33.1, and PostgreSQL 17.11. GoTrue 2.197.0 runs in the same stack.
- The Java process has active loopback connections to PostgreSQL 56432, matching the backend and migration configuration. GoTrue points to the stack-local `db:5432`.
- Frontend configuration points to Auth 58000 and backend 58080. GoTrue and the backend specify issuer `http://localhost:58000/auth/v1`. The backend also points to the local JWKS and is configured for ES256.
- GoTrue SMTP points to `mail:1025` on the shared isolated Docker network. Mailpit reports ready. No test message was sent, so end-to-end delivery is unverified. Application invitations use development links and the invitation outbox worker is disabled.
- Configured endpoints, inspected bindings, and observed database sockets support local isolation. Checks targeted only the isolated deployment. Original application ports and hosted Supabase were not contacted.

## Build provenance and migrations

The runtime workspace is a staged copy without Git metadata. No frontend `.next/BUILD_ID` or backend `META-INF/build-info.properties` marker was found in the inspected locations. Compared with reviewed revision `00a7c8c5fdad1f68b2c547f95aeee9eddd143d12`, 92 backend and 130 frontend tracked source files match byte-for-byte. Three backend test files and two frontend sign-in files differ. No tracked files in those directories were missing. The comparison covers source files in the runtime workspace and cannot establish the exact compiled or served build.

The runtime contains Flyway resources V1–V10. A read-only query of the isolated `projectflow.flyway_schema_history` catalog returned versions 1 through 10, each with success true. Backend startup Flyway is disabled. The initial default PostgreSQL login was denied and the configured local migration role was used for the successful metadata query. No application data was queried.

## Automated HTTP observations

All requests were credential-free GETs with proxy and redirect following disabled. A PASS on a protected probe denotes the expected anonymous denial only.

| Probe | Expected | Observed | Status |
| --- | --- | --- | --- |
| Frontend `/` | Local sign-in redirect | HTTP 307, local `/login` destination | PASS |
| Frontend `/login` | Endpoint responds | HTTP 200 | PASS |
| Backend `/actuator/health` | Health UP | HTTP 200, `UP` | PASS |
| Backend `/actuator/health/readiness` | Readiness payload | HTTP 401, payload unavailable | BLOCKED |
| Backend `/api/v1/users/me` | Anonymous access denied | HTTP 401 | PASS |
| Auth `/auth/v1/health` | Auth health payload | HTTP 401, payload unavailable | BLOCKED |
| Auth `/auth/v1/.well-known/jwks.json` | Public ES256 key exposed | HTTP 200, ES256 advertised | PASS |
| Mailpit `/readyz` | Sink reports ready | HTTP 200 | PASS |

Eight HTTP probes returned responses. Six passed and two readiness assertions were blocked by anonymous HTTP 401. No product defect was confirmed. Functional sign-in, rendered UI, outbound-mail behavior, and the exact running build remain unverified.
