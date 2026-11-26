# Isolated defensive security checks

Run the [defensive check suite](defensive-checks.py) from the repository root with Python 3. It requires the reviewed local stack, the baseline synthetic credentials, and the verified Batch 4 state. It reuses the fixture launch checks and uses a fixed list of GET and OPTIONS requests. The only POSTs are approved local Auth grants. HTTP redirects and proxies are disabled. Evidence contains status summaries only.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 security-testing/defensive-checks.py
```

The suite covers anonymous and invalid sessions, matched identity, manager-only reads, tenant and conversation boundaries, headers, CORS, response minimization and input boundaries. Batch 4 additionally verifies authorized task permission rejection and nonauthor comment rejection. The Java Selenium suite covers application sign-out and signed-out workspace access. See the [security assessment](../reports/test-results/batch-4-security.md) and [passive ZAP procedure](zap/README.md).

The assessment uses the OWASP Web Security Testing Guide categories for authentication, authorization, session management and client-side CORS. [OWASP Web Security Testing Guide](https://wstg.owasp.org/latest/2-Introduction/)
