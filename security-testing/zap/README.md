# ZAP offline passive analysis

The official ZAP 2.17.0 ARM64 container imported five anonymous responses from explicitly approved local frontend, backend and Auth public-key URLs. The host capture used GET with redirects and proxies disabled. The container started with `--network none`, no published ports, no mounts, dropped capabilities, and a bounded time and resource budget. The import job uses `sendRequests: false` and the plan has no crawling or active scan jobs. [Official ZAP Docker documentation](https://www.zaproxy.org/docs/docker/) · [Offline HAR import job](https://www.zaproxy.org/docs/desktop/addons/import-export/automation/)

With the official image available locally, run from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 security-testing/zap/offline-passive.py
```

The runner selects the official cached image by digest, checks isolation before starting the disposable scanner container, and copies only the anonymous capture and plan into it. It retains raw HAR, logs and scanner output in private ignored storage. The scanner never contacts the application directly.

The run produced five alert types. Review them against the observed route and controls before classifying any as a vulnerability. [Sanitized assessment](../../reports/test-results/batch-5-zap.md)
