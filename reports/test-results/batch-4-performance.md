# Batch 4 local performance benchmark

**Start** November 27, 2026 at 02:04:20 +05:30. Apache JMeter 5.6.3 on JDK 25.0.2. The downloaded archive matched the official SHA-512 checksum. [Apache JMeter release](https://jmeter.apache.org/download_jmeter.cgi)

One already authorized Member A1 synthetic session was opened before the benchmark and reused throughout. Six isolated backend endpoints were exercised in each stage using GET with one second of pacing per virtual user. The request set covered workspace, project, task, filtered My Tasks, sprint, and Activity Feed. HTTP 200 was required for each sampler. See the [plan and wrapper](../../performance-testing/jmeter/README.md).

| Stage | Users | Configured duration | Samples | Mean ms | Median ms | P90 ms | P95 ms | P99 ms | Requests/s | Errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 1 | 13 s | 12 | 40.92 | 28.0 | 49 | 181 | 181 | 1.04 | 0 / 0.0% |
| Load | 3 | 18 s | 48 | 20.42 | 19.0 | 33 | 36 | 52 | 2.92 | 0 / 0.0% |
| Sustained | 5 | 24 s | 105 | 17.12 | 17.0 | 25 | 28 | 32 | 4.65 | 0 / 0.0% |

Throughput is calculated from first request start to last completion. Percentiles use nearest rank. All three stages completed with **165 samples and zero errors**.

### Resource monitoring

| Stage | Process | Sampled peak CPU | Sampled peak RSS |
| --- | --- | ---: | ---: |
| Baseline | frontend | 22.0% | 237.8 MiB |
| Baseline | backend | 18.0% | 209.0 MiB |
| Load | frontend | 0.4% | 171.3 MiB |
| Load | backend | 7.0% | 96.3 MiB |
| Sustained | frontend | 0.1% | 172.5 MiB |
| Sustained | backend | 9.5% | 119.8 MiB |

No health, repeated error, resource or watchdog guard tripped. CPU and RSS are sampled process observations and exclude database and container overhead. The faster later stages may reflect warmed caches or runtime state. The baseline's 12 samples make tail percentiles coarse.

These measurements describe the local staged runtime, fixed dataset and single reused identity. Production throughput, multi-identity contention and capacity limits were outside this benchmark. Raw JTL and logs stay under `fixtures/.local/jmeter/20261127-020420/`.

## Official beta applicability

These samples belong to the historical isolated runtime and are not beta benchmarks. No new load was applied. The [beta report](../../docs/official-beta-compatibility.md) provides the current regression evidence and fixture limitations.
