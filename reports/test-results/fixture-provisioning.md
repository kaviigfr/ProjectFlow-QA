# Phase 4A fixture provisioning preflight

| Field | Value |
| --- | --- |
| Run | FIX-20261127-01 |
| Preflight started | 2026-11-27 00:46:29 +05:30 (Asia/Colombo) |
| Approved namespace | `pfqa-202611270001` |
| Provisioning status | BLOCKED before the first persistent write |
| Environment | Frontend `http://localhost:53000`, backend `http://127.0.0.1:58080`, Auth `http://localhost:58000`, Mailpit `http://127.0.0.1:58025` |

## Environment and build

The Node and Java listeners run as the local workspace user. Their working directories match the isolated runtime manifest. Docker publishes Auth, Mailpit, and PostgreSQL on loopback. Java has established database connections to local port 56432. A read-only query reconfirmed successful Flyway migrations V1–V10. The running backend and GoTrue use issuer `http://localhost:58000/auth/v1`.

The frontend serves the ProjectFlow sign-in page from a runtime workspace with Next.js development route artifacts. The served sign-in HTML had no link to the forgot-password route. The backend runs from the runtime workspace's `target/classes`. The source comparison against `00a7c8c5fdad1f68b2c547f95aeee9eddd143d12` found 92 matching backend files, three differing backend test files, 130 matching frontend files and two differing frontend sign-in files. There was no immutable build identifier tying the served artifacts to the reviewed revision.

| Credential-free GET | Observation |
| --- | --- |
| Frontend root | HTTP 307 to the local sign-in page |
| Frontend sign-in | HTTP 200 and ProjectFlow sign-in title |
| Backend health | HTTP 200, `UP` |
| Anonymous backend identity | HTTP 401 |
| Local Auth JWKS | HTTP 200, ES256 key advertised |
| Mailpit readiness | HTTP 200 |

## Delivery blocker

GoTrue is on the isolated internal Docker network with SMTP configured at `mail:1025`. No GoTrue email routing override or Mailpit relay or forwarding configuration was observed. Mailpit has a data-only mount and no custom command arguments. SMTP delivery was inspected through configuration. Actual account confirmation mail remains unverified.

The running ProjectFlow backend has `INVITATION_DELIVERY_MODE=development` and `INVITATION_OUTBOX_WORKER_ENABLED=false`. The runtime implementation returns local development invitation links in this mode. It does not send application invitation emails to Mailpit. Provisioning stopped before account registration because this fails the required delivery preflight. Neither Auth confirmation nor application invitation messages were sent.

The messaging manifest lists four conversations and intended participants. It lacks explicit message bodies, senders, and counts. Define those before authorizing message writes under a manifest-only approval.

## Expected versus actual

Read-only collision queries found zero matching Auth addresses, profile labels, and organization slugs. A fresh collision check is required at the start of an approved retry.

| Resource | Expected | Created in this run |
| --- | ---: | ---: |
| Local Auth accounts | 6 | 0 |
| Application profiles | 6 | 0 |
| Organizations | 2 | 0 |
| Invitations sent and accepted | 4 | 0 |
| Projects | 3 | 0 |
| Tasks | 12 | 0 |
| Sprints | 3 | 0 |
| Conversations | 4 | 0 |
| Synthetic messages | Pending manifest details | 0 |

Authenticated identity and profile verification, role and tenant checks, invitation delivery, task assignments, sprint states, chat membership, and message persistence remain NOT RUN. Anonymous HTTP 401 verifies the signed-out API guard only. The fixture verification mode requires a provisioned baseline and was not run. No passwords or fixture sessions were generated, no writes or restarts occurred, and no product defect was confirmed.

## Phase 4B preflight · FIX-20261127-02

**Started** 2026-11-27 00:54:07 +05:30 (Asia/Colombo).

The user authorized development links for the four application invitations. The worker remains disabled. Application invitation email delivery is **BLOCKED** by this configuration. Invitation acceptance via development links is **NOT RUN**. The manifest now specifies two DMs, a public channel, a private channel, and three messages per conversation, all in Tenant A. The runtime chat controller and service support DMs, both channel visibility settings, participant management, and message readback. This was a source review.

The repeated read-only checks confirmed the two application process directories, isolated loopback bindings for the gateway, database, and Mailpit, successful Flyway versions V1–V10, and the local Auth issuer and SMTP target. GoTrue runs on the internal Docker network and points to `mail:1025`. Mailpit showed no relay or forwarding configuration. No email was sent.

| Automated HTTP probe | Observed |
| --- | --- |
| Frontend root | HTTP 307 to the local sign-in page |
| Frontend sign-in | HTTP 200, password-update banner absent |
| Frontend sign-in with `password=updated` | HTTP 200, password-update banner present |
| Backend health | HTTP 200, `UP` |
| Anonymous backend identity | HTTP 401 |
| Auth public keys | HTTP 200, ES256 key advertised |
| Mailpit readiness | HTTP 200 |

### Runtime authentication stop condition

The staged sign-in page and form add password-recovery configuration, a password-update banner, and a conditional recovery link. The staged frontend also includes password-recovery pages and handlers outside the reviewed revision. The read-only comparison of the two sign-in responses confirmed that the running frontend serves the changed authentication UI. The banner observation does not establish that a password changed, that recovery is enabled, or that credential validation differs. Exact build provenance remains unverified. The user's stop condition for authentication-related runtime differences applied before the first write.

### Expected and actual

Read-only namespace queries returned zero matching Auth addresses, profile labels, and organization slugs for `pfqa-202611270001`.

| Resource | Approved | Created in Phase 4B |
| --- | ---: | ---: |
| Local Auth accounts and app profiles | 6 each | 0 each |
| Organizations | 2 | 0 |
| Invitations and acceptances | 4 each | 0 each |
| Projects | 3 | 0 |
| Tasks | 12 | 0 |
| Sprints | 3 | 0 |
| Tenant A conversations | 4 | 0 |
| Synthetic messages | 12 | 0 |

Account confirmation through Mailpit, authenticated profile provisioning, role checks, sprint and task validation, message persistence, channel access, and cross-tenant access checks are **NOT RUN**. Fixture runner verification is **NOT RUN** because there is no baseline. The signed-out HTTP 401 establishes only anonymous API denial. All 27 human cases remain **NOT RUN**.

## Phase 4C provisioning · FIX-20261127-03

**Preflight started** 2026-11-27 00:59:01 +05:30 (Asia/Colombo).
**Namespace** `pfqa-202611270001`.
**Result** Approved baseline provisioned and verified by automated local API checks.

The [staged QA runtime baseline](../../docs/qa-runtime-baseline.md) documents the five source differences, recovery behavior, and source/build fingerprints. The user approved this variant subject to review and the local safety checks. The repeat preflight matched the application working directories, confirmed loopback bindings and isolated PostgreSQL, found successful migrations V1–V10, and found zero matching Auth addresses, app profile labels, and organization slugs before provisioning. The frontend root returned 307, sign-in returned 200, backend health returned 200 and UP, the anonymous identity request returned 401, and local Auth JWKS and Mailpit readiness returned 200.

### Expected and actual

| Resource | Expected | Actual |
| --- | ---: | ---: |
| Local Auth accounts | 6 | 6 |
| Mailpit account confirmations | 6 | 6 |
| Authenticated app profiles | 6 | 6 |
| Organizations | 2 | 2 |
| Development invitations issued and accepted | 4 | 4 |
| Tenant A projects, tasks, sprints | 2 / 8 / 2 | 2 / 8 / 2 |
| Tenant B projects, tasks, sprints | 1 / 4 / 1 | 1 / 4 / 1 |
| Tenant A conversations | 4 | 4 |
| Persisted messages | 12 | 12 |

### Stage evidence

| Stage | Sanitized observation | Status |
| --- | --- | --- |
| Account registration and confirmation | Six local signups returned 200. Each had one matching confirmation email in Mailpit and a local confirmation redirect. Password sign-in then returned 200, and the backend returned the expected authenticated subject for all six. | PASS |
| Application profiles | All six profile reads matched the authenticated subject and synthetic display alias. | PASS |
| Organizations and development invitations | Each organization read confirmed its creator as OWNER. All four invitation creates returned 201 and all four acceptances returned 200. Each acceptance used the target confirmed recipient and a local, unexpired development link. | PASS |
| Roles and fixture baseline | Tenant A directory matched one OWNER, one ADMIN and two MEMBERs. Tenant B matched one OWNER and one MEMBER. Runner verify mode passed for identities, roles, fixture fields and assignments. Expected sprint states were A1 ACTIVE, A2 PLANNED and B1 COMPLETED. | PASS |
| Messaging | Both DMs and both channels matched exact participant sets. Each of the two participants read back the expected three messages with the correct senders in each conversation. | PASS |
| Visibility and tenant isolation | Tenant A nonparticipants could discover the public channel. Both DMs and the private channel were hidden from their nonparticipants. Nonparticipant message reads returned 404. Cross-tenant organization reads returned 404 in both directions, and Tenant B member reads of all four Tenant A conversations returned 404. Tenant B's conversation list was empty. | PASS |
| Application invitation email delivery | Development links exercised genuine invitation acceptance. The email worker remains disabled. | BLOCKED |
| Human functional test cases | Automated fixture operations and verification were performed. No human-operated cases were executed. | NOT RUN |

An initial tooling check treated a paginated empty organization response as an array and stopped before application writes. The response parser was corrected to use the supported collection format, and the verified stage then proceeded. No product defect was identified.

Private credentials and resource IDs were kept in ignored fixture state with restricted permissions. Auth sessions and invitation links were kept out of the recorded evidence. No external mail was sent. The run did not restart services, modify application source, reset data, or touch unrelated records.
