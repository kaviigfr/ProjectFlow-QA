# Bounded JMeter benchmark

[ProjectFlow read-only plan](projectflow-readonly.jmx) requests workspace, project, task, My Tasks filtered results, sprint and Activity Feed on the isolated backend. A single approved Member A1 session is opened before load and reused in three stages. The plan uses GET, disables redirects and embedded resource downloads, and requires HTTP 200. Request paths stay on loopback. [JMeter CLI documentation](https://jmeter.apache.org/usermanual/get-started.html)

| Profile | Virtual users | Ramp | Duration | Pacing per user |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 1 | 1 s | 13 s | 1 s per request |
| Small load | 3 | 3 s | 18 s | 1 s per request |
| Short sustained | 5 | 5 s | 24 s | 1 s per request |

Use the wrapper from the repository root. It applies the reviewed topology guard and fixed workload limits. It requires a local JMeter binary.

```sh
QA_JMETER=/path/to/apache-jmeter/bin/jmeter python3 performance-testing/jmeter/run-benchmark.py
```

The wrapper creates a restricted temporary properties file for the bearer token and removes it afterward. No token is passed on the command line. The stage stops if repeated health, sample-error or resource thresholds trip. CPU and RSS for the isolated application processes are sampled every two seconds. Per-process thresholds are CPU above 180% or RSS growth of more than 256 MiB in two consecutive observations. The runner also stops on two consecutive unhealthy observations, three failed samples at the end of two consecutive observations, or a stage watchdog timeout. A failed stage prevents subsequent stages.

Result CSV, process logs and summary JSON stay under `fixtures/.local/jmeter/`. The [sanitized benchmark](../../reports/test-results/batch-4-performance.md) records local measurements without response bodies or tokens.
