# Initial isolated smoke run

**Run ID** SMK-20261127-01
**Timestamp** 2026-11-27 00:31:17 +05:30 (Asia/Colombo)
**Method** Automated, credential-free curl GET probes with a five-second timeout and proxy bypass.
**Environment** Isolated frontend on `http://localhost:53000` and backend on `http://127.0.0.1:58080`.

Before probing, the isolated apps manifest was checked against the two loopback listeners. The Node and Java process working directories matched the manifest workspace, whose source root matched the original ProjectFlow repository. The manifest specifies frontend 53000 and backend 58080. Process paths, private environment values, redirects containing secrets, cookies, and raw frontend response bodies were excluded from this record. The manifest did not establish exact runtime equivalence to the reviewed Git revision.

| Probe | Request | Expected | Observed evidence | Status |
| --- | --- | --- | --- | --- |
| SMK-01 | Frontend `GET /` | Redirect to local sign-in | HTTP 307, destination `http://localhost:53000/login` | PASS |
| SMK-02 | Frontend `GET /login` | HTTP 200 | HTTP 200 | PASS |
| SMK-03 | Backend `GET /actuator/health` | HTTP 200, status UP | HTTP 200, JSON status `UP`, groups `liveness` and `readiness` | PASS |
| SMK-04 | Backend `GET /api/v1/users/me` without credentials | HTTP 401 | HTTP 401 | PASS |

The first attempt from the default shell sandbox produced curl connection errors and no HTTP response. The escalated read-only retry produced the observations above. The four rows count the final outcomes of those probes.

HTTP status checks do not establish visual rendering or authenticated behavior. No human-operated browser checks were performed. Authenticated smoke was blocked at the run level pending approved local identities and fixtures. Manual cases retain their default NOT RUN status. No application credentials, hosted Supabase requests, service restarts, or mutation requests were used.
