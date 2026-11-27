# Batch 5 offline ZAP assessment

ZAP 2.17.0 completed on November 27, 2026. The official Linux ARM64 image imported five anonymous loopback GET responses with replay disabled. Inspection before container start confirmed network mode `none`, no published ports and no mounts. The passive wait and report jobs completed successfully. The scanner did not send traffic to any service. [Offline procedure](../../security-testing/zap/README.md)

| Rule | Maximum scanner risk | Review |
| --- | --- | --- |
| 10021 · Missing X-Content-Type-Options | Low | The public local Auth JWKS response lacked `nosniff`. The frontend and backend samples carried it. This is a verified header observation at the JSON key endpoint. No vulnerability was established. |
| 10202 · Absence of Anti-CSRF Tokens | Medium | The anonymous sign-in form was flagged by passive inspection. Runtime anti-CSRF sufficiency remains unverified. |
| 10055 · CSP notices | Medium | Multiple variants applied to the staged Next.js frontend. The reviewed development header policy contains inline allowances and dev-only script evaluation. Production CSP effectiveness remains unverified. |
| 10044 · Big redirect | Low | The local root returned 307 with a roughly 10 KB framework response. The captured anonymous body had no detected credential markers. Sensitive information exposure was not established. |
| 10109 · Modern Web Application | Informational | Frontend technology observation. |

There were five alert types and twelve recorded instances across the five samples. These are passive observations and candidate findings. No new product vulnerability was confirmed. The analysis covered anonymous responses only and excluded active requests, crawler coverage, authenticated routes, production settings and expired-token behavior. Raw evidence remains Git-ignored.
