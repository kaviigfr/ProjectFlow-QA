# Playwright read-only QA batch

The runner uses real Chromium browser sessions against the isolated ProjectFlow application. It runs browser assertions and authenticated GETs through the frontend API. The browser network guard allows same-origin GET/HEAD and one sign-in action per context. It blocks other browser writes and off-origin requests. Authenticated fixture actions that mutate persistent state are outside this runner.

## Run

From the repository root:

```sh
npm --prefix automation/playwright install
npm --prefix automation/playwright exec -- playwright install chromium
npm --prefix automation/playwright test
```

With an existing offline installation, set `PROJECTFLOW_PLAYWRIGHT_MODULE` to the absolute path to Playwright's `index.mjs` and optionally set `PROJECTFLOW_CHROMIUM_PATH` to a compatible local Chromium executable. Current runs use the approved fixture namespace `pfqa-202611270001` and its restricted credential and fixture state files in `fixtures/.local/`. No account values are logged. The preflight checks the exact loopback addresses, health, anonymous identity denial, the local ES256 key, Mailpit readiness, and fixture metadata.

Output is written under `fixtures/.local/playwright/<run>/`, which is private and Git-ignored. Browser cases attempt a screenshot and trace after authentication, with the account panel masked in screenshots. Traces and diagnostic files may still contain fixture labels, IDs, or session material. Share only reviewed summaries. Run output distinguishes complete case mappings from read-only subsets. A failed assertion returns a nonzero exit status. See the [execution strategy](../../docs/accelerated-execution.md).
