# Smoke test checklist

Record build, environment, tester, timestamp, outcome, and evidence for each check. See the [initial smoke evidence](../../reports/test-results/initial-smoke.md).

- [ ] Match both listeners to the isolated runtime manifest before making requests.
- [ ] Confirm the frontend root routes to sign-in and the sign-in endpoint responds.
- [ ] Confirm backend health reports UP and an anonymous request to the identity endpoint is denied.
- [ ] Inspect the signed-out sign-in screen using TC-AUTH-001.
- [ ] After fixture approval, run profile, organization, project, and task smoke cases TC-AUTH-002, TC-ORG-001, TC-PRJ-001, and TC-TASK-001.
