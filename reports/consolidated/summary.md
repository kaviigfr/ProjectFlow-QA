# ProjectFlow QA consolidation

Local isolated ProjectFlow runtime on ports 53000, 58080, 58000 and 58025.

Each suite uses its latest selected local artifact, with its own timestamp. Earlier runs remain in the archived batch reports. Counts overlap across frameworks and are not unique requirement totals.

## Official beta supplement

Exact-beta regression on December 1, 2026: 36 frontend and 11 backend tests passed. The independent display-name contract passed 3 tests and the QA framework passed 9. Zero failures or skips were observed in those suites. The tables below retain the historical staged-runtime results and their original dates. [Scope and remaining checks](../../docs/official-beta-compatibility.md).

## Historical suite results

| Suite | Evidence time (Asia/Colombo) | PASS | FAIL | SKIPPED | BLOCKED | NOT RUN |
| --- | --- | --- | --- | --- | --- | --- |
| JUnit and Mockito framework unit | 2026-11-27T14:48:28+05:30 | 9 | 0 | 0 | 0 | 0 |
| Selenium browser | 2026-11-27T02:07:13+05:30 | 9 | 0 | 0 | 0 | 0 |
| REST Assured | 2026-11-27T14:35:46+05:30 | 18 | 0 | 0 | 0 | 0 |
| PostgreSQL JDBC | 2026-11-27T02:07:13+05:30 | 8 | 0 | 0 | 0 | 0 |
| Playwright browser and GET | 2026-11-27T02:08:43+05:30 | 15 | 0 | 0 | 0 | 0 |
| Newman requests | 2026-11-27T02:07:52+05:30 | 14 | 0 | 0 | 0 | 0 |
| Standalone defensive controls | 2026-11-27T02:06:14+05:30 | 13 | 0 | 0 | 1 | 1 |
| JMeter benchmark stages | 2026-11-27T02:04:20+05:30 | 3 | 0 | 0 | 0 | 0 |

## Coverage and defects

- Catalog: 24 requirements, 19 full and 5 partial automated mappings.
- Human cases: 2 PASS, 0 FAIL, 0 BLOCKED and 25 NOT RUN.
- Confirmed product defects in the register: 0.
- Application invitation email delivery and genuine expired-token verification remain BLOCKED.

## Security

Offline ZAP passive analysis reported 5 candidate alert types. No vulnerability was confirmed.

## Performance

| Stage | Users | Samples | Mean ms | Median ms | P90 ms | P95 ms | P99 ms | Requests/s | Error % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline | 1 | 12 | 40.92 | 28.0 | 49 | 181 | 181 | 1.04 | 0.0 |
| Small load | 3 | 48 | 20.42 | 19.0 | 33 | 36 | 52 | 2.92 | 0.0 |
| Short sustained | 5 | 105 | 17.12 | 17.0 | 25 | 28 | 32 | 4.65 | 0.0 |

Local benchmark observations. Production capacity and service-level guarantees are outside the benchmark.
