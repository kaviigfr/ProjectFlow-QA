# ZAP passive-only procedure

Batch 4 had no installed ZAP executable, desktop app or local image. Passive scanning is **NOT RUN** and there are no scanner alerts to triage.

When a local ZAP installation is available, create an empty local-only context restricted to explicitly reviewed URLs on the isolated frontend `http://localhost:53000` and backend `http://127.0.0.1:58080`. Include the local Auth public key endpoint only if it is part of the review. Keep the proxy bound to loopback. Enable **Only scan messages in scope**, use Safe mode, and disable external callbacks, update checks and out-of-scope connection paths for the session. Disable crawlers, active scanning and unsolicited requests. Supply only explicit local GET and OPTIONS traffic and follow no redirects. [ZAP passive scanner options](https://www.zaproxy.org/docs/desktop/ui/dialogs/options/pscanner/)

Store the session and raw alerts privately. Record alert name, route family, risk and confidence without tokens, cookies, identifiers or bodies. Treat every alert as unverified until reviewed against the local runtime configuration and reproduced safely. Document confirmed issues, informational observations and false positives separately.
