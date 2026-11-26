# Isolated ProjectFlow QA environment

| Component | Address |
| --- | --- |
| Frontend | `http://localhost:53000` |
| Backend | `http://127.0.0.1:58080` |
| Local Auth gateway | `http://localhost:58000` |
| Local Mailpit | `http://127.0.0.1:58025` |
| Local PostgreSQL | `127.0.0.1:56432` |

## Preflight

1. Confirm that loopback listeners belong to the isolated deployment. Match frontend and backend working directories to the local apps manifest and the supporting service bindings to the isolated Docker project.
2. Record the reviewed revision and the runtime build identifier or the best available manifest evidence separately. Record unresolved differences before using results for release decisions.
3. Confirm that the frontend points to the local Auth gateway and API, the backend points to local PostgreSQL and the local JWT issuer/JWKS, and Auth SMTP resolves to isolated Mailpit. Record only sanitized host, port, and configuration observations.
4. Inspect Flyway history using a read-only connection to the confirmed local database. Compare the successful versions with the runtime migration resources.
5. Check backend health, signed-out routing, the Auth public key endpoint, and the Mailpit readiness endpoint. Send credential-free GET requests to the allowlisted loopback URLs with proxy and redirects disabled.

The [environment verification record](../reports/test-results/environment-verification.md) captures the Phase 3 observations and limitations. Before provisioning, obtain approval under the [test data management plan](test-data-management.md).
