# Batch 4 security assessment

**Environment** Reviewed isolated runtime and synthetic fixtures only. Checks recorded November 27, 2026 at 02:06:14 +05:30.

**Methods** Python 3 standard-library GET and CORS OPTIONS checks, approved application API boundary checks, and Selenium 4.34.0 logout verification with Chromium 159.0.8154.6. The suite uses OWASP testing categories as a review framework. [OWASP Web Security Testing Guide](https://wstg.owasp.org/latest/2-Introduction/)

| Check | Status | Sanitized observation |
| --- | --- | --- |
| SEC-AUTH-ANON | PASS | HTTP 401; Bearer challenge present: True |
| SEC-AUTH-INVALID | PASS | HTTP 401 |
| SEC-AUTH-VALID | PASS | HTTP 200; expected subject matches: True |
| SEC-VERTICAL-READ | PASS | HTTP 403; manager-only invitation list |
| SEC-MANAGER-READ | PASS | HTTP 200; accepted entries present: True |
| SEC-TENANT-NESTED | PASS | Organization/project/task/sprint HTTP: 404, 404, 404, 404 |
| SEC-PARTICIPANTS | PASS | Nonparticipant ADMIN, cross-tenant DM and private channel reader HTTP: 404, 404, 404 |
| SEC-HEADERS | PASS | HTTP 200; verified framing, CSP, MIME, referrer and permissions controls: True |
| SEC-CORS-UNTRUSTED | PASS | Backend preflight HTTP 403; allow-origin present: False |
| SEC-CORS-SEPARATE-FRONTEND | PASS | Backend preflight HTTP 403; allow-origin present: False |
| SEC-HEALTH-REDACTION | PASS | HTTP 200; top-level fields limited to status/groups: True |
| SEC-DIRECTORY-REDACTION | PASS | HTTP 200; four entries expose only fixture ID, name and role: True |
| SEC-BOUNDARY | PASS | Out-of-contract page size returned HTTP 400 |
| SEC-EXPIRED | BLOCKED | No genuine expired fixture token was available for replay. |
| SEC-ZAP | NOT RUN | Use the separate local-only passive procedure when ZAP is available. |

The standalone suite recorded **13 PASS, 0 FAIL, 1 BLOCKED, and 1 NOT RUN**. Selenium verified that sign-out returned to the sign-in page and revisiting the protected dashboard required authentication. This establishes browser-session behavior. Immediate revocation of a separate bearer token was outside that check.

The approved disposable API cases returned 403 for an assigned MEMBER's non-status edit, an unassigned MEMBER's status edit, and a nonauthor comment edit. All three records matched their expected readback. Only the mentioned recipient received the mention notification. The Owner-only role transition path was exercised through the approved promotion and restoration. An ADMIN role-change write attempt was outside the approved batch.

### Findings and limitations

| Classification | Result |
| --- | --- |
| Confirmed vulnerabilities | None in the tested scope |
| Unverified scanner alerts | No scan performed. No alerts available for review. |
| Informational observations | The direct backend preflight rejected the separate frontend origin. The tested UI uses its same-origin server proxy. Development CSP includes dev-only allowances in source; production configuration remains unassessed. |
| False positives | None classified |
| Expired bearer token | Runtime rejection BLOCKED because no genuine expired fixture token was available. The reviewed backend checks issuer, JWT timestamps and presence of an expiration. |
| ZAP passive scan | NOT RUN. No local executable, desktop app, or existing image was available. |

No external traffic, active scanning, crawling, callback or destructive probing was used. Application invitation email delivery remains BLOCKED. Raw private execution data is under `fixtures/.local/security/`. [ZAP local passive procedure](../../security-testing/zap/README.md)

## Official beta applicability

The observations above belong to the historical isolated run. New [beta fixture checks](../../docs/official-beta-compatibility.md) verify selected role, tenant and recovery decisions. Genuine local Auth recovery, provider-token expiry and broader live QA security acceptance remain pending.
